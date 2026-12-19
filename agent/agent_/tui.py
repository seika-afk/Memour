# this specific file (tui.py) is ai generated  for minimal tui tests .
import asyncio
import importlib

from rich.text import Text
from textual import work
from textual.app import App, ComposeResult
from textual.containers import Horizontal, VerticalScroll
from textual.theme import Theme
from textual.widgets import Input, Rule, Static

TYPE_DELAY = 0.008

MONO = Theme(
    name="mono",
    primary="#ffffff",
    secondary="#aaaaaa",
    accent="#ffffff",
    foreground="#ffffff",
    background="#111111",
    surface="#111111",
    panel="#111111",
    success="#ffffff",
    warning="#aaaaaa",
    error="#aaaaaa",
    dark=True,
)


def extract_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "".join(parts)
    return ""


class Message(Horizontal):
    """One row: dim label on the left, white text on the right."""

    def __init__(self, label: str, text: str, role: str) -> None:
        super().__init__(classes=f"msg {role}")
        self._label = label
        self.body = Static(Text(text), classes="body")

    def compose(self) -> ComposeResult:
        yield Static(self._label, classes="label")
        yield self.body


class ChatApp(App):
    CSS = """
    Screen {
        background: #111111;
        color: #ffffff;
        padding: 1 2;
    }

    #chat {
        border: dashed #555555;
        border-title-color: #ffffff;
        border-title-align: center;
        padding: 1 2;
        background: #111111;
        scrollbar-size-vertical: 1;
        scrollbar-color: #555555;
        scrollbar-color-hover: #888888;
        scrollbar-color-active: #ffffff;
        scrollbar-background: #111111;
        scrollbar-background-hover: #111111;
        scrollbar-background-active: #111111;
    }

    .msg { height: auto; }
    .label { width: 6; color: #666666; }
    .body { width: 1fr; color: #ffffff; }
    .user .body { text-style: bold; }
    .error .body { text-style: italic; color: #aaaaaa; }

    Rule { color: #333333; margin: 1 0; }

    #prompt {
        margin-top: 1;
        border: dashed #555555;
        border-title-color: #666666;
        background: #111111;
        color: #ffffff;
        padding: 0 1;
    }
    #prompt:focus {
        border: dashed #ffffff;
        border-title-color: #ffffff;
        background: #111111;
    }
    #prompt > .input--cursor { background: #ffffff; color: #111111; }
    #prompt > .input--selection { background: #444444; color: #ffffff; }
    #prompt > .input--placeholder { color: #555555; }
    """

    BINDINGS = [
        ("ctrl+c", "quit", "Quit"),
        ("ctrl+l", "clear", "Clear"),
    ]

    graph = None
    runtime_config = None
    chunk_cls = None

    def __init__(self) -> None:
        super().__init__()
        self.ready = asyncio.Event()
        self.register_theme(MONO)
        self.theme = "mono"

    def compose(self) -> ComposeResult:
        chat = VerticalScroll(id="chat")
        chat.border_title = "[ AGENT CHAT ]"
        yield chat

        prompt = Input(id="prompt")
        prompt.border_title = "[ message · q to quit ]"
        yield prompt

    def on_mount(self) -> None:
        self.query_one("#prompt", Input).focus()
        self.load_graph()

    @work(exclusive=True, group="init")
    async def load_graph(self) -> None:
        mod = await asyncio.to_thread(
            importlib.import_module, "agent.agent_.graph.main_graph"
        )
        msgs = await asyncio.to_thread(importlib.import_module, "langchain_core.messages")
        self.chunk_cls = msgs.AIMessageChunk

        self.graph, self.runtime_config = await mod.initiate_graph()
        self.ready.set()

    def action_clear(self) -> None:
        self.query_one("#chat", VerticalScroll).remove_children()

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        text = event.value.strip()
        event.input.value = ""

        if not text:
            return
        if text.lower() in {"q", "/quit", "/exit"}:
            self.exit()
            return

        chat = self.query_one("#chat", VerticalScroll)
        if chat.children:
            await chat.mount(Rule(line_style="dashed"))

        await chat.mount(Message("you", text, "user"))
        ai = Message("ai", "...", "ai")
        await chat.mount(ai)
        chat.scroll_end(animate=False)

        event.input.disabled = True
        self.stream_reply(text, ai)

    @work(exclusive=True, group="chat")
    async def stream_reply(self, user_input: str, message: Message) -> None:
        chat = self.query_one("#chat", VerticalScroll)
        prompt = self.query_one("#prompt", Input)

        # If the first message is sent before the agent finished loading, wait here.
        await self.ready.wait()

        queue: asyncio.Queue[str | None] = asyncio.Queue()
        shown = ""

        async def typewriter() -> None:
            nonlocal shown
            while True:
                piece = await queue.get()
                if piece is None:
                    return
                for ch in piece:
                    shown += ch
                    message.body.update(Text(shown))
                    chat.scroll_end(animate=False)
                    if TYPE_DELAY and queue.qsize() < 10:
                        await asyncio.sleep(TYPE_DELAY)
                    else:
                        await asyncio.sleep(0)

        typer_task = asyncio.create_task(typewriter())

        try:
            async for chunk, _metadata in self.graph.astream(
                {"messages": [{"role": "user", "content": user_input}]},
                config=self.runtime_config,
                stream_mode="messages",
            ):
                if not isinstance(chunk, self.chunk_cls):
                    continue
                text = extract_text(chunk.content)
                if text:
                    await queue.put(text)
        except Exception as exc:  # noqa: BLE001
            await queue.put(None)
            await typer_task
            message.body.update(Text(f"error: {exc}"))
            message.add_class("error")
        else:
            await queue.put(None)
            await typer_task
            if not shown:
                message.body.update(Text("(no response)"))
                message.add_class("error")
        finally:
            chat.scroll_end(animate=False)
            prompt.disabled = False
            prompt.focus()


if __name__ == "__main__":
    ChatApp().run()
