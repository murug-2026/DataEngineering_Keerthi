flowchart TD
    A([Start]) --> B[/Enter Student Marks/]
    B --> C[Calculate Total]
    C --> D{Marks >= 50?}
    D -->|Yes| E[Display Pass]
    D -->|No| F[Display Fail]
    E --> G([End])
    F --> G