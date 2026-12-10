## 4. 프로젝트 설치 및 실행 방법

### 4.1 개발 환경

- 운영체제: Windows
- Python: 3.12
- 주요 라이브러리: aioquic, cryptography, matplotlib, numpy
- 개발 도구: Visual Studio Code
- 네트워크 실험 도구: Clumsy

### 4.2 프로젝트 다운로드

GitHub 저장소에서 프로젝트를 다운로드합니다.

```bash
git clone https://github.com/mayjun56/quic-tcp-file-transfer.git
cd quic-tcp-file-transfer
```

### 4.3 가상환경 생성 및 라이브러리 설치

Windows PowerShell 기준입니다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4.4 테스트 파일 생성

```powershell
.\.venv\Scripts\python.exe generate_test_files.py
```

1MiB, 10MiB, 50MiB 크기의 테스트 파일이 `test_files/` 폴더에 생성됩니다.

### 4.5 TCP 파일 전송

첫 번째 터미널에서 서버를 실행합니다.

```powershell
.\.venv\Scripts\python.exe tcp/benchmark_server.py
```

두 번째 터미널에서 클라이언트를 실행합니다.

```powershell
.\.venv\Scripts\python.exe tcp/benchmark_client.py
```

10MiB 파일을 5회 전송하고 평균 전송 시간과 속도를 출력합니다.

### 4.6 QUIC 파일 전송

먼저 로컬 테스트용 인증서를 생성합니다.

```powershell
.\.venv\Scripts\python.exe quic/generate_cert.py
```

첫 번째 터미널에서 QUIC 서버를 실행합니다.

```powershell
.\.venv\Scripts\python.exe quic/server.py
```

두 번째 터미널에서 QUIC 클라이언트를 실행합니다.

```powershell
.\.venv\Scripts\python.exe quic/benchmark_client.py
```

10MiB 파일을 5회 전송하고 평균 전송 시간과 속도를 출력합니다.

### 4.7 성능 분석 결과 확인

```powershell
.\.venv\Scripts\python.exe analyze_results.py
```

측정 데이터와 비교 그래프는 `results/` 폴더에 저장됩니다.

현재 분석 프로그램은 기존에 측정한 실험 데이터를 바탕으로 CSV와 그래프를 생성합니다. 새로운 성능 측정을 자동으로 실행하는 프로그램은 아닙니다.

### 4.8 네트워크 환경별 성능 측정

Clumsy를 이용하여 다음 네 가지 환경을 비교하였습니다.

1. Normal: 기본 환경
2. Lag 50ms: 지연 50ms 설정
3. Drop 1%: 패킷 손실 1% 설정
4. Lag 100ms + Drop 1%: 지연 및 패킷 손실 복합 설정

실험은 Windows 로컬 루프백 주소 `127.0.0.1`에서 진행하였습니다.

각 환경에서 TCP와 QUIC으로 10MiB 파일을 5회씩 전송하여 총 40회의 측정 데이터를 확보하였습니다.

Clumsy의 설정값은 실제 전송 구간의 지연 및 패킷 손실률과 정확히 일치한다고 보장할 수 없습니다.