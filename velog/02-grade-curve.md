## 들어가며

USWDS 색 단계는 0(흰색)부터 100(검정)까지 고르게 늘어서 있습니다. 그런데 단계마다 흰 바탕과의 대비를 적어 보면 고르지 않습니다. 단계 0에서 10으로 갈 때는 대비가 0.36 늘지만, 90에서 100으로 갈 때는 5.51이 늡니다.

이 글은 그 가파름이 어디서 오는지 따라갑니다. 답은 짧습니다. 단계 숫자는 대비를 로그 눈금에 고르게 찍은 것이고, 그래서 대비는 단계에 따라 지수로 커집니다. 이 한 가지를 알면 팔레트를 만들 때 무엇으로 판정하고 무엇으로 고를지가 정리됩니다.

이 숫자 체계가 왜 생겼는지는 앞선 글 [왜 USWDS가 나왔나 — 색 단계 숫자 이전의 이야기](https://klcubedutyfree-code.github.io/color-grade-series/01-why-uswds.html)에서 다룹니다.

## 대비는 빼기가 아니라 나누기다

WCAG 대비는 두 색의 밝기를 빼지 않고 나눕니다.[1] 밝기는 상대 휘도 Y로 재고, 흰색이 1, 검정이 0입니다.[2]

$$
\text{대비} = \frac{Y_{\text{밝은 색}} + 0.05}{Y_{\text{어두운 색}} + 0.05}
$$

흰 바탕에서는 분자가 1.05로 고정됩니다. 그러면 분모가 0.05에 가까워질수록 비율이 급하게 커집니다. Y가 0.20에서 0.05로 0.15 줄면 대비는 4.2에서 10.5로 6.3 늘고, 0.05에서 0으로 0.05만 줄어도 21까지 10.5가 더 늡니다.

0.05는 화면 반사와 주변광 몫입니다.[3] 실제 화면의 검정도 빛을 조금 되돌려 보내서 완전한 0이 아니라는 가정입니다. 이 값이 없으면 검정 쪽 분모가 0이 되어 대비가 끝없이 커집니다. 그래서 WCAG 대비의 최댓값은 흰색과 검정의 대비, 1.05 ÷ 0.05 = 21입니다.[4]

## 단계는 대비의 로그 눈금이다

USWDS 단계는 흰 바탕 대비를 로그 눈금 위에 고르게 찍은 숫자입니다. 식으로 쓰면 이렇습니다.

$$
\text{흰 바탕 대비} = 21^{\,\text{단계}/100}
$$

지수(단계/100)는 0, 0.1, 0.2 … 처럼 같은 간격으로 늘어나는 등차수열입니다. 그 지수를 21에 씌운 결과는 매번 21^0.1 ≈ 1.356을 곱하는 등비수열이 됩니다. 등비수열은 값이 클수록 다음 칸까지 더 많이 뛰므로, 검정 쪽으로 갈수록 대비가 가파르게 커집니다.

![단계가 오를수록 흰 바탕 대비는 지수로 커진다](https://klcubedutyfree-code.github.io/color-grade-series/images/grade-contrast.png)

*WCAG 대비 식과 21^(단계/100)로 계산 · 단계 0~100, 5단계 간격*

밑이 21인 것은 단계 0을 흰색(대비 1), 단계 100을 검정(대비 21)에 맞추기 위해서입니다. 거꾸로 쓰면 단계 = 100 × log₂₁(흰 바탕 대비)이고, 단계 50은 로그 눈금으로 흰색과 검정의 딱 가운데(√21 ≈ 4.58)입니다.

이렇게 잡으면 두 색의 대비가 단계 차이 하나로 정해집니다. 대비 = 21^(차이/100)이므로 차이 40이면 3.38:1(큰 글자 AA), 50이면 4.58:1(본문 AA), 70이면 8.43:1(본문 AAA)입니다. 어느 단계에서 시작하든, 어떤 색상이든 같습니다. 이것이 USWDS의 「매직 넘버」입니다.[5]

USWDS 공식 문서는 단계마다 휘도 범위를 표로 줄 뿐 이 공식을 내세우지는 않습니다. 이 식은 그 표의 가운데를 꿰는 이상 곡선입니다. 예를 들어 단계 50의 계산값 Y = 0.179는 공식 범위 0.175~0.183 안에 듭니다.[6]

## 휘도는 색이 아니다

휘도 Y는 색 그 자체가 아니라 색의 밝기 한 면입니다. 색은 숫자 세 개(채널 셋)로 나타내야 하는데, Y는 그 셋을 하나로 요약한 값입니다.

$$
Y = 0.2126\,R + 0.7152\,G + 0.0722\,B
$$

여기서 R · G · B는 화면값의 감마를 풀어낸 선형 값입니다.[2] 숫자 셋을 다른 숫자 셋으로 바꾸는 변환(sRGB ↔ XYZ ↔ LMS ↔ OKLab)은 되돌릴 수 있습니다. 같은 색을 다르게 적은 것일 뿐이기 때문입니다. 반면 셋을 하나로 줄이는 Y는 나머지 두 칸의 정보를 버리고, 되돌릴 수 없습니다.

그래서 Y가 같아도 색은 다를 수 있습니다. 아래 셋은 Y가 모두 약 0.18이고, 흰 바탕 대비가 약 4.5:1로 같습니다.

| 색 | X | Y | Z | 색도 (x, y) |
| --- | --- | --- | --- | --- |
| `#767676` 회색 | 0.171 | 0.18 | 0.196 | (0.313, 0.329) |
| `#ed0000` 빨강 | 0.349 | 0.18 | 0.016 | (0.640, 0.330) |
| `#008900` 초록 | 0.090 | 0.18 | 0.030 | (0.300, 0.600) |

컬러 사진을 흑백으로 바꾸면 남는 것이 대략 Y입니다. 위 셋은 흑백 사진에서 같은 회색으로 찍힙니다. 색을 서로 다르게 만드는 것은 X와 Z입니다.

X · Y · Z는 1931년 국제조명위원회(CIE)가 설계한 축입니다. 밝기를 전부 Y에 몰아넣고, X와 Z는 밝기를 하나도 갖지 않도록 만들었습니다. 그 대가로 X와 Z는 실제 빛으로는 만들 수 없는 가상의 원색이 되었습니다.[7] 실무에서는 X와 Z 대신 밝기를 나눠 없앤 색도 좌표 x · y를 씁니다. 그래서 색은 흔히 "Y(밝기) + x · y(색도)"로 나눠 말합니다. 소문자 y(색도)와 대문자 Y(휘도)는 다른 값입니다.[8]

WCAG가 대비를 Y 하나로만 재는 것은 일부러 그렇게 한 것입니다. 글자를 읽을 수 있는지는 주로 밝기 차이에 달려 있습니다. 색각 이상이 있으면 빨강과 초록의 차이는 사라질 수 있어도, 밝기 차이는 대부분 남습니다. 다만 적색맹에게는 빨강이 실제보다 어둡게 보이므로 "모두에게 똑같이"가 아니라 "대부분에게"입니다.[9]

## 휘도와 명도는 다른 양이다

휘도 Y는 눈에 들어오는 빛의 양이고, OKLCH의 L(명도)은 사람이 느끼는 밝기입니다.[10] 하나는 물리량, 하나는 지각량입니다. 빛을 두 배로 하면 Y는 두 배가 되지만, 두 배 밝게 느끼지는 않습니다.

OKLCH의 L은 이렇게 구합니다.

1. 선형 RGB를 섞어 눈의 세 원뿔세포 응답에 가까운 l · m · s를 만든다.[11]
2. l · m · s에 각각 따로 세제곱근을 씌운다.
3. 그 결과를 다시 섞어 L을 만든다.

핵심은 2번의 "각각 따로"입니다. 비선형 연산과 섞기는 순서를 바꾸면 결과가 달라집니다. 0.05와 0.63을 먼저 평균 내고 세제곱근을 씌우면 0.698이지만, 세제곱근을 먼저 씌우고 평균 내면 0.613입니다.

회색은 l = m = s = Y로 세 채널이 같습니다. 그래서 순서가 상관없고, 명도가 휘도의 세제곱근으로 딱 떨어집니다.

$$
L_{\text{OKLCH}} = Y^{1/3} \quad (\text{회색일 때만})
$$

유채색은 채널 값이 벌어져 있어서 이 식에서 벗어납니다. 순수 파랑은 Y = 0.072라 세제곱근은 0.416이지만, 실제 OKLCH L은 0.452입니다. OKLCH L이 같다고 Y가 같다는 보장은 없고, 그래서 대비가 같다는 보장도 없습니다.

## 팔레트 도구로 옮기기

접근성을 지키는 팔레트 도구의 원칙은 하나입니다. 판정은 휘도 Y로 하고, OKLCH는 색을 찾는 데만 씁니다.

1. **단계에서 Y 목표를 구한다.** Y = 1.05 ÷ 21^(단계/100) − 0.05.
2. **색상과 채도를 고정하고 L을 탐색한다.** OKLCH L을 이분 탐색해서, sRGB로 바꾼 색의 Y가 목표에 맞는 값을 찾는다. 유채색은 L이 Y만으로 정해지지 않으므로 공식으로 바로 구하지 않는다.
3. **색 영역을 넘으면 채도를 깎는다.** 모든 색상이 모든 단계를 같은 진하기로 낼 수는 없다. 깎았다는 표시를 남긴다.
4. **최종 hex로 대비를 다시 잰다.** 8비트로 반올림하면 Y가 조금 움직이고, 단계에 허용 범위를 두면 차이 50이라도 4.5:1에 못 미칠 수 있다.

3번의 한계는 꽤 큽니다. 순수 파랑은 Y가 0.072로 단계 약 71이 최대입니다. 이보다 밝은 파랑은 채도를 내려야만 만들 수 있습니다. 거꾸로 순수 노랑은 Y가 0.928로 단계 약 2입니다. 노랑을 어둡게 내리면 갈색이나 올리브로 바뀝니다.

단계 숫자는 설계에 쓰는 눈금이고, 통과 여부는 늘 실제 대비 계산값으로 판정합니다.

## 맺으며

검정 쪽이 가파른 것은 결함이 아니라 설계입니다. 대비가 나누기라서 단계를 로그 눈금으로 잡았고, 그 덕에 「단계 차이 50이면 본문 AA」라는 덧셈 규칙 하나가 모든 색상에 통합니다. 기억할 것은 셋입니다. 대비는 휘도 Y로 잰다. 단계는 그 대비의 로그다. 색을 고르는 눈금(명도)과 판정하는 눈금(휘도)은 다르다.

같은 0~100 눈금을 KRDS는 어떻게 다르게 정의하는지는 다음 글 [같은 0~100, 다른 정의 — KRDS와 USWDS의 색 단계](https://klcubedutyfree-code.github.io/color-grade-series/03-krds-vs-uswds.html)에서 이어집니다.

## 주석

원문은 그대로 옮겼습니다.

1. "(L1 + 0.05) / (L2 + 0.05), where L1 is the relative luminance of the lighter of the colors" — [W3C, WCAG 2.1 · contrast ratio](https://www.w3.org/TR/WCAG21/#dfn-contrast-ratio)
2. "normalized to 0 for darkest black and 1 for lightest white" · "L = 0.2126 \* R + 0.7152 \* G + 0.0722 \* B" — [W3C, WCAG 2.1 · relative luminance](https://www.w3.org/TR/WCAG21/#dfn-relative-luminance)
3. "The .05 value used is based on Typical Viewing Flare" — [W3C, Understanding SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html)
4. "Contrast ratios can range from 1 to 21 (commonly written 1:1 to 21:1)." — [W3C, WCAG 2.1 · contrast ratio](https://www.w3.org/TR/WCAG21/#dfn-contrast-ratio)
5. "A magic number of 40+ results in WCAG 2.0 AA Large Text contrast" · "50+ results in WCAG 2.0 AA contrast" · "70+ results in WCAG 2.0 AAA contrast" — [USWDS, Color overview](https://designsystem.digital.gov/design-tokens/color/overview/)
6. "each grade conforms to a specific range of values for relative luminance" · 표의 등급 50 줄: 최소 0.175, 최대 0.183 — [USWDS, Color overview](https://designsystem.digital.gov/design-tokens/color/overview/)
7. "Y is the luminance" · "imaginary colors … have no physical reality" — [Wikipedia, CIE 1931 color space · Meaning of X, Y and Z](https://en.wikipedia.org/wiki/CIE_1931_color_space#Meaning_of_X,_Y_and_Z)
8. "The chromaticity is then specified by the two derived parameters x and y" — [Wikipedia, CIE 1931 color space · CIE xyY](https://en.wikipedia.org/wiki/CIE_1931_color_space#CIE_xyY_color_space)
9. "For a protanope, the brightness of red is much reduced compared to normal." — [Wikipedia, Color blindness](https://en.wikipedia.org/wiki/Color_blindness)
10. "A perceptual color space is desirable when doing many kinds of image processing." — [Björn Ottosson, A perceptual color space for image processing](https://bottosson.github.io/posts/oklab/#a-perceptual-color-space-for-image-processing)
11. 선형 sRGB → l · m · s → 세제곱근(cbrtf) → L · a · b 순서의 변환 코드 — [Björn Ottosson, Converting from linear sRGB to Oklab](https://bottosson.github.io/posts/oklab/#converting-from-linear-srgb-to-oklab)
