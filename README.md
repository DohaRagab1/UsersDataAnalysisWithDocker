# User Data Analysis with Docker


## Project Overview

This projects simply containerize a python script to analyze users data using Docker. Analyzing users dataset after collecting it from an API, and getting insights and visualizations form this data.

This script automatically saves the generated plots in an output directory on your machine to ensure portability.

This work was developed as part of the Introduction to Docker Course in the ITI Data Engineering Track.


## Project Workflow

1. The Python script loads the users dataset.

2. It performs basic data analysis and visualization.

3. Instead of displaying plots interactively, the script automatically saves visualizations to the outputs folder.

4. The application is packaged into a Docker container.

5. The `outputs` directory is mounted as a Docker volume to store generated plots locally.


## Technologies Used

* Python
* Pandas
* Matplotlib
* Docker


## Docker Setup

First build the Docker Image

```docker build -t user-analysis-app .```

Then run the Container and mount the local outputs folder so that generated plots are saved on the local machine.

**Linux / Mac**

```docker run -v $(pwd)/outputs:/app/outputs user-analysis-app```

**Windows (Docker Desktop)**

```docker run -v ${PWD}/outputs:/app/outputs user-analysis-app```

After running the container, the script prints analysis results in the terminal, and the generated plots are automatically saved inside the `outputs` folder.


## Docker Hub Image

The image is also available on Docker Hub.

Pull it directly using:

```docker pull doharagab2/user-analysis-app```

Then run:

```docker run -v $(pwd)/outputs:/app/outputs doharagab2/user-analysis-app```

## Project Structure

```
UsersDataAnalysisWithDocker/
│
├── dockerfile
├── users.csv
├── requirements.txt
├── script/
│   └── analysis.py
│
└── outputs/
```

### dockerfile

Defines the Docker image used to run the Python analysis script

### users.csv

The dataset used for analysis, collected from API.

### requirements.txt

Contains all Python dependencies required by the project

### script/

Folder contains the Python analysis script

### outputs/

Folder where generated plots and analysis results are saved
