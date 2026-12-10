# 색 단계 숫자 읽기

색 단계 0~100과 매직넘버를 다룬 세 편의 컬럼입니다.

1. 프리퀄 — 왜 USWDS가 나왔나 — 색 단계 숫자 이전의 이야기
2. 본편 — 색 단계 숫자는 왜 검정 쪽에서 가팔라질까
3. 후속 — 같은 0~100, 다른 정의 — KRDS와 USWDS의 색 단계

읽기: https://klcubedutyfree-code.github.io/color-grade-series/

## 폴더

- `src/` 원고(마크다운) — 글을 고칠 때는 여기만 고칩니다.
- `docs/` GitHub Pages 로 내보내는 HTML · 그림
- `velog/` 벨로그 업로드용 마크다운(제목 줄 없음, 그림 · 글 링크는 위 주소로 연결)
- `tools/charts.py` 차트를 계산식에서 SVG 로 그림, `tools/build.py` 원고 → `docs/` · `velog/`

다시 만들기:

```
python tools/charts.py
python tools/build.py
```

PNG 는 SVG 를 브라우저로 2배 크기로 찍은 것입니다.
