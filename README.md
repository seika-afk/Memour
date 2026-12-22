# Memour
An Autonomous Memory Agent , that 
- auto updates its memory on any file addition,update,deletion in a folder into chroma DB (with Daemon)
- exposes memory via mcp  (MCP)
- answers according to the memory, rather than reading whole directory (Agent/tui)

Demo available as `demo.mp4`
## How to use 

The insallation process is little tedious, ask clanker if you get stuck somewhere

1. Git clone it and use `uv sync` to install dependencies

2. Default folder is `inbox` , you can change it from `config.yaml`

3. first be the root project's location 

    - Start daemon with `uv run python -m Watcher.Daemon.main`

    - Put any files or folders inside the `inbox` folder 
        (for first time it will install a mini embedding model(~100mb))

    - it auto updates chromaDB in folder `~/chroma_db`

4. You can connect the mcp to your claude or whatsoever ai 

    - go to mcp folder 

    - run this `uv run fastmcp install claude-desktop main_mcp.py`

    - update the location of uv to `which uv ` in ` ~/.config/Claude/claude_desktop_config.json `

if there are any dependencies related issues ,just use this as reference , it essentially uses root of the project as running codebase rather than  running from root .

```
"mcpServers": {
    "memour": {
      "command": "/home/seika/.local/bin/uv",
      "args": [
        "run",
        "--project",
        "/home/seika/--> location to where you have stored/localagentone",
        "fastmcp",
        "run",
        "/home/seika/-> location to where you have stored/localagentone/memour_server/main_mcp.py"
      ],
      "env": {},
      "transport": "stdio",
      "cwd": "/home/seika/-> location/localagentone",
      "timeout": 30000,
      "keep_alive": true
    }
```

5. Or Just use the provided tui 

    - add .env inside agent/agent_
    - set "API KEY" of openrouter
    - if you are using smtg else,change base url from config 
    - you can also change model from  config


6. Run tui from root of project : `uv run python -m agent.agent_.tui `


### Note 
I am currently studying about context engineering ,agentic memory, human memories ,anything related to context .
so in a week or so update it to include dealing with memories and context.

### Opensource
->
Since its available for free to  use , do whatsoever with it.
