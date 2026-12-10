
# QUIC 기반 고성능 파일 전송 및 네트워크 환경별 성능 분석 시스템

## 1. 프로젝트 소개

본 프로젝트는 Python을 이용하여 TCP와 QUIC 기반 파일 전송 프로그램을 구현하고, 네트워크 환경 변화에 따른 전송 성능을 비교하는 시스템입니다.

## 2. 개발 환경

- OS: Windows
- Language: Python 3.12
- IDE: Visual Studio Code
- Database: 사용하지 않음
- Libraries: aioquic, cryptography, matplotlib
- Network Testing Tool: Clumsy
- Version Control: Git / GitHub

## 3. 주요 기능

- TCP 기반 파일 전송
- QUIC 기반 파일 전송
- 10MiB 테스트 파일 전송
- 전송 시간 및 속도 측정
- 네트워크 지연 및 패킷 손실 환경 실험
- CSV 결과 저장
- 성능 비교 그래프 생성

## 4. 프로젝트 실행 방법

### TCP 서버 실행

```bash
python tcp/benchmark_server.py
```

### TCP 클라이언트 실행

다른 터미널에서 실행합니다.

```bash
python tcp/benchmark_client.py
```

### QUIC 서버 실행

```bash
python quic/server.py
```

### QUIC 클라이언트 실행

다른 터미널에서 실행합니다.

```bash
python quic/benchmark_client.py
```

### 결과 분석

```bash
python analyze_results.py
```

## 5. 성능 측정 결과

10MiB 파일을 각 환경에서 5회 전송하여 평균 전송 시간을 측정하였습니다.

| Network Condition | TCP (s) | QUIC (s) |
|---|---:|---:|
| Normal | 0.0333 | 2.4432 |
| Lag 50ms | 14.8548 | 15.0411 |
| Drop 1% | 0.1314 | 4.1378 |
| Lag 100ms + Drop 1% | 16.5477 | 208.4149 |

## 6. 실험 결과 분석

기본 환경에서는 TCP의 전송 시간이 QUIC보다 짧았습니다.

지연 환경에서는 두 프로토콜 모두 전송 시간이 크게 증가하였으며, 비슷한 성능을 보였습니다.

패킷 손실 환경에서는 TCP와 QUIC 모두 기본 환경보다 전송 시간이 증가하였습니다.

지연과 패킷 손실을 동시에 적용한 복합 환경에서는 QUIC의 전송 시간이 크게 증가하였습니다.

본 실험은 Windows 로컬 환경에서 Python으로 구현한 프로그램을 측정한 결과이며, 실제 인터넷 환경에서의 일반적인 프로토콜 성능을 의미하지는 않습니다.

## 7. 향후 개선 사항

- 다양한 파일 크기에서 추가 성능 측정
- 실제 네트워크 환경에서의 성능 비교
- QUIC 성능 저하 원인 분석
- 전송 결과 시각화 기능 개선

## 8. 실험 결과 파일

측정 데이터와 비교 그래프는 results 폴더에 저장됩니다.

