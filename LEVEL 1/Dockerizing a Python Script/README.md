## Dockerizing a Python Script — python-script (data processing demo)

This small demo builds a Python-based Docker image that runs `process_data.py`, which reads `data.csv` and prints a summary using pandas. It's useful for testing local Docker builds and for learning how to include or mount data files into containers.

### Files
- `Dockerfile` — builds a slim Python image, installs requirements, copies the project, and runs `process_data.py`.
- `requirements.txt` — pip requirements (currently `pandas`).
- `process_data.py` — example script that reads `data.csv` and prints `df.describe()`.
- `data.csv` — sample data file used by the script.

### Prerequisites
- Docker (Docker Desktop on Windows recommended)
- Internet access during `docker build` for pip installs (unless you vendor wheels)

### Build the image (from the `Dockerizing a Python Script` folder)

PowerShell (project root = `C:\Users\...\Dockerizing a Python Script`):

```
docker build -t python-script .
```

### Run the container

1) If `data.csv` is already in the project folder and was copied into the image during build, simply run:

```
docker run --rm python-script
```

2) If you prefer to mount a local `data.csv` at runtime (recommended for testing different datasets without rebuilding):

PowerShell (mount the project folder into the container):

```
# from Dockerizing a Python Script folder
docker run --rm python-script
OR
docker run --rm -v ${PWD}:/Dockerizing a Python Script -w /Dockerizing a Python Script python-script
```

Or mount a single file (Windows example — replace the left path with your absolute path):

```
docker run --rm -v C:\full\path\to\Dockerizing a Python Script\data.csv:C:\Dockerizing a Python Script\data.csv -w C:\Dockerizing a Python Script python-script
```

Linux/macOS example:

```
docker run --rm -v $(pwd):/Dockerizing a Python Script -w /Dockerizing a Python Script python-script
```

### Notes about the Dockerfile
- The `Dockerfile` uses `python:3.9-slim`. The image includes pip by default.
- `requirements.txt` lists `pandas`. On most platforms pip will install prebuilt wheels for pandas; if pip tries to compile dependencies on your platform you'll need to add OS packages (gcc, build-essential, etc.) to the image. Example Dockerfile snippet to add build deps:

```
FROM python:3.9-slim
RUN apt-get update && apt-get install -y build-essential gcc && rm -rf /var/lib/apt/lists/*
WORKDIR /Dockerizing a Python Script
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python","process_data.py"]
```

### Improving `process_data.py` for flexibility
- Consider accepting a path or environment variable so the script doesn't rely on a hard-coded `data.csv` file. Example:

```
import os
import sys
import pandas as pd

data_path = os.environ.get('DATA_PATH', 'data.csv')
if not os.path.exists(data_path):
    print(f"ERROR: {data_path} not found inside container. Mount or include it in the image.", file=sys.stderr)
    sys.exit(2)

df = pd.read_csv(data_path)
print(df.describe())
```

Then run with a custom file via env var:

```
docker run --rm -e DATA_PATH=/Dockerizing a Python Script/data.csv -v ${PWD}:/Dockerizing a Python Script -w /Dockerizing a Python Script python-script
```

### Troubleshooting
- Build fails during `pip install`: check network access and consider adding build dependencies (see Dockerfile snippet above).
- At runtime you get `FileNotFoundError: data.csv`: either include `data.csv` in the build context (it will be copied by `COPY . .`) or mount it with `-v` as shown above.
- If you see permission errors when mounting on Windows, ensure the drive is shared with Docker Desktop (Settings → Resources → File Sharing) and use an absolute path.

### Quick checklist
- [ ] Build succeeded: `docker build -t python-script .`
- [ ] Run locally with built-in data: `docker run --rm python-script`
- [ ] Or mount local data for testing: `docker run --rm -v ${PWD}:/Dockerizing a Python Script -w /Dockerizing a Python Script python-script`

### License
- MIT — use or adapt as you like.
