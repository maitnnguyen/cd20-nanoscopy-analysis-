# src/io/dryad.py

from pathlib import Path
import requests
from tqdm import tqdm


class DryadDownloader:
    """
    Download files from Dryad and save locally.
    """

    def __init__(self, output_dir: str = "data/raw"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def download_file(
        self,
        url: str,
        filename: str | None = None,
        chunk_size: int = 8192,
    ) -> Path:
        """
        Download a single file.
        """

        if filename is None:
            filename = url.split("/")[-1]

        output_path = self.output_dir / filename

        response = requests.get(url, stream=True)
        response.raise_for_status()

        total_size = int(
            response.headers.get("content-length", 0)
        )

        with open(output_path, "wb") as f:
            with tqdm(
                total=total_size,
                unit="B",
                unit_scale=True,
                desc=filename,
            ) as pbar:

                for chunk in response.iter_content(
                    chunk_size=chunk_size
                ):
                    if chunk:
                        f.write(chunk)
                        pbar.update(len(chunk))

        return output_path

# src/io/dryad.py

def ensure_dir(path: str | Path):
    Path(path).mkdir(
        parents=True,
        exist_ok=True
    )
