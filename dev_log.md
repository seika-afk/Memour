Followed some of the principles from book "pragmatic Programmer"

- No open windows : Dont leave bad designs, wrong decisions to fix later on future
> Decisions of making it modular : Core / modes 

- remember the big picture : focus on the flow of data

- write code in such a way , that ,that particular component is easier to change without affecting other component (ETC)
> Used config.yaml : binding files in Core

- DRY : dont repeat  yourself
    - essentially ,dont write the same value everywhere ,later to change it, you will have to locaate everywhere.
    - eg. use config for values

- Follow Orthogonality 
    - make Files /codebase in components ,
    like lego pieces, they can connect and be removed very easily
    - modular
    - something like decorator pattern
> Core

- Write shy code, abstracted, dont reveal anything unnecessary to other modules.

- keep test cases integrated
