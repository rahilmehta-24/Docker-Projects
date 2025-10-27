# my-nginx-app

A minimal demo that serves a static `index.html` with nginx inside Docker. Useful for testing local Docker builds and GitHub Actions CI for container images.

Contents
- `Dockerfile` - builds an nginx image and copies `index.html` into the container
- `index.html` - sample test page

Requirements
- Docker installed and running (Docker Desktop on Windows)

Local build & run

1. Build the image (run from the project root where `Dockerfile` lives):

```powershell
docker build -t my-nginx-app .
```

2. Run the container and map port 80 to host port 8080:

```powershell
docker run -d -p 8080:80 my-nginx-app
```

3. Verify the page (open in a browser):

http://localhost:8080

or from PowerShell:

```powershell
curl http://localhost:8080
```

Notes on Dockerfile name and build errors
- On macOS/Linux (and Docker Desktop's Linux backend) the Docker CLI expects the file to be named exactly `Dockerfile` (capital D, lowercase f). A common error is `failed to read dockerfile: open Dockerfile: no such file or directory` when the file is mis-cased or named `DockerFile` or `dockerfile.txt`.
- If you get that error, verify the exact filename in the project root and that there are no hidden extensions.

GitHub Actions CI
- This repository includes a workflow at `.github/workflows/docker-image.yml` that builds the image and publishes it to GitHub Container Registry (ghcr.io) on push or pull request to `main` / `master`.
- The workflow uses the automatically-provided `GITHUB_TOKEN` to authenticate to ghcr.io and push packages. The image will be tagged as:

```
ghcr.io/<owner>/my-nginx-app:latest
ghcr.io/<owner>/my-nginx-app:<commit-sha>
```

If you prefer Docker Hub instead, update the workflow to use `docker/login-action` with Docker Hub credentials (store them as repository secrets) and change the tag accordingly.

Troubleshooting
- If build fails complaining about the Dockerfile not found — check casing and that the file is in your build context.
- If GitHub Actions can't push the image, verify workflow permissions and that the repository has package/registry write permissions for the token. See GitHub docs on GitHub Packages/Container Registry.

License
- CC0 (public domain) — feel free to adapt for your needs.
