
from pathlib import Path
import os

# 테스트 파일을 저장할 폴더
folder = Path(__file__).resolve().parent / "test_files"
folder.mkdir(exist_ok=True)

# 생성할 파일 크기 (MiB)
file_sizes = [1, 10, 50]

# 파일 생성
for size in file_sizes:
    file_path = folder / f"test_{size}MB.bin"

    with open(file_path, "wb") as file:
        remaining = size * 1024 * 1024

        while remaining > 0:
            chunk_size = min(1024 * 1024, remaining)
            file.write(os.urandom(chunk_size))
            remaining -= chunk_size

    print(f"{size} MiB 파일 생성 완료: {file_path}")

print("모든 테스트 파일 생성 완료!")
