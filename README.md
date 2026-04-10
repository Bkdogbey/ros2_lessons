# iHuman Lab — ROS 2 Workshop for Undergraduates

A 4-lesson practical course built around the Crazyflie 2.1 drone.

## Structure

```
ros2_lessons/
├── lesson1/
│   ├── lesson1_intro.qmd      ← Slides (present)
│   ├── lab1_notebook.qmd      ← Lab notebook (code live)
│   └── custom.scss
├── lesson2/
│   ├── lesson2_deep_dive.qmd
│   ├── lab2_notebook.qmd
│   └── custom.scss
├── lesson3/
│   ├── lesson3_crazyflie.qmd
│   ├── lab3_notebook.qmd
│   └── custom.scss
├── lesson4/
│   ├── lesson4_sugarcoat.qmd
│   ├── lab4_notebook.qmd
│   └── custom.scss
└── code/                       ← Standalone .py files
```

## Rendering

**Slides** (for presenting):
```bash
quarto preview lesson1/lesson1_intro.qmd
```

**Lab notebooks** (for live coding, like Jupyter):
```bash
quarto preview lesson1/lab1_notebook.qmd
```

Students can also open `.qmd` files directly in **VS Code** (with Quarto extension) or **JupyterLab** and run cells interactively — just like Jupyter notebooks.

## Prerequisites

- Ubuntu 22.04
- ROS 2 Humble
- Quarto CLI (https://quarto.org/docs/get-started/)
- Python 3.10+

## Lesson Progression

| # | Topic | Key Activity |
|---|-------|-------------|
| 1 | ROS 2 Basics | Write pub/sub nodes from scratch |
| 2 | Deep Dive | Build services, launch files, custom msgs |
| 3 | Crazyflie | Fly a real drone with raw ROS 2 |
| 4 | Sugarcoat | Rapid experiments with the lab framework |
