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

### 4.9 실제 LAN 환경에서 TCP 및 QUIC 파일 전송

기존 로컬 루프백 실험 외에, 동일한 공유기에 연결된 두 컴퓨터를 이용하여 실제 LAN 환경에서 파일 전송 실험을 진행하였습니다.

- 서버: Windows 데스크톱 (유선 LAN)
- 클라이언트: Windows 노트북 (Wi-Fi)
- 서버 IPv4 주소: `192.168.55.42` (실험 당시 주소)
- 전송 파일: 10MiB
- 측정 횟수: TCP 및 QUIC 각각 5회

**TCP 전송**

서버 컴퓨터에서 다음 명령어를 실행합니다.

```powershell
.\.venv\Scripts\python.exe tcp/benchmark_server.py --host 0.0.0.0
```

클라이언트 컴퓨터에서 다음 명령어를 실행합니다.

```powershell
.\.venv\Scripts\python.exe tcp/benchmark_client.py --host 192.168.55.42
```

**QUIC 전송**

서버 컴퓨터에서 인증서를 생성합니다.

```powershell
.\.venv\Scripts\python.exe quic/generate_cert.py
```

이어서 서버를 실행합니다.

```powershell
.\.venv\Scripts\python.exe quic/server.py --host 0.0.0.0
```

클라이언트 컴퓨터에서 다음 명령어를 실행합니다.

```powershell
.\.venv\Scripts\python.exe quic/client.py --host 192.168.55.42
```

QUIC 전송을 5회 반복하려면 다음 명령어를 사용합니다.

```powershell
1..5 | ForEach-Object { .\.venv\Scripts\python.exe quic/client.py --host 192.168.55.42 }
```

`192.168.55.42`는 실험에 사용한 서버 주소입니다. 다른 네트워크에서는 서버 컴퓨터의 실제 IPv4 주소로 변경해야 합니다.

방화벽 설정에 따라 TCP 연결 포트와 UDP 4433번 포트의 인바운드 허용이 필요할 수 있습니다. QUIC 인증서는 내부 실습용 자체 서명 인증서이며, 클라이언트의 인증서 검증이 비활성화되어 있으므로 실제 서비스용 보안 설정으로 사용해서는 안 됩니다.

**LAN 실험 결과**

| 프로토콜 | 평균 전송 시간 | 평균 유효 전송 속도 |
|---|---:|---:|
| TCP | 0.7384초 | 약 13.54 MiB/s |
| QUIC | 2.7341초 | 약 3.66 MiB/s |

평균 유효 전송 속도는 10MiB를 평균 전송 시간으로 나누어 계산하였습니다.

이번 실험에서는 TCP가 QUIC보다 약 3.7배 빠른 전송 시간을 기록하였습니다. 다만 이 결과는 구현 방식과 실험 환경의 영향을 받으므로 프로토콜 자체의 일반적인 성능 차이로 해석할 수 없습니다.

회차별 측정 데이터는 `results/lan_comparison.csv`에 저장되어 있습니다.