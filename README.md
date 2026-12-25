# 데이터 과학 교실

[![첫 화면. 산점도의 점을 끌면 회귀 직선이 따라 움직인다](docs/site/preview.png)](https://nabilera1.github.io/data-science-class/)

**학습 사이트: https://nabilera1.github.io/data-science-class/**

고등학교 데이터 과학 수업 자료입니다. 넘파이 배열에서 시작해 판다스로 표를 다듬고, 그래프로 묻고, 직선으로 예측하는 데까지 갑니다. 모든 코드를 브라우저에서 바로 고쳐 실행할 수 있습니다.

| 내용 | 설명 |
| --- | --- |
| 수업 10편 | 배열, 축, 조건, 표, 묶기, 다듬기, 그래프, 합치기, 회귀, 탐구 프로젝트 |
| 연습 20문제 | 스스로 점검하는 문제. 힌트와 풀이가 있습니다 |
| 판다스 20제 | 교사 연수에서 쓴 문제. 자료가 미리 준비되어 있습니다 |

## 폴더

| 폴더 | 내용 |
| --- | --- |
| `lessons/` | 수업 글, 예제, 연습 문제의 원고 |
| `docs/` | 배포되는 학습 사이트 |
| `tools/` | 원고를 실행해 검증하고 사이트를 만드는 도구 |
| `2026 데이터과학/`, `넘파이/`, `판다스/`, `matplotlib 학습/`, `Jupyter_notebook/` | 수업에서 쓴 원본 코드 |
| `퀴즈/` | 캐글 대비 판다스 연수 자료 |
| `출처.md` | 다른 곳에서 가져온 자료의 출처와 이용 조건 |

## 원고를 고칠 때

`lessons`의 글을 고친 뒤 저장소 맨 위에서 실행합니다. 예제의 결과를 다시 계산하고, 연습 문제의 풀이가 점검을 통과하는지 확인합니다.

```bash
pip install numpy pandas matplotlib
python tools/build.py
python tools/pages.py
```

## 저자 연락처

김동균(nabilera1@naver.com)  
웹사이트 : [teacher.wikidocs.net](https://teacher.wikidocs.net/)  
블로그 : [blog.naver.com/nabilera1](https://blog.naver.com/nabilera1)
