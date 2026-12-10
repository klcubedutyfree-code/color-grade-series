## 들어가며

색 단계 0~100과 「차이 50이면 4.5:1」이라는 매직넘버는 미국 연방정부 디자인 시스템 USWDS에서 나왔습니다. 그런데 이 숫자 체계는 처음부터 있던 것이 아닙니다. 연방 웹사이트가 제각각이던 문제를 풀려고 2015년에 디자인 시스템이 생겼고, 접근성이 법으로 묶이면서 2019년에 색을 숫자로 다루는 방식이 들어왔습니다.

이 글은 그 순서를 따라가며, 색 단계 숫자가 왜 필요했는지를 다룹니다.

## 제각각이던 연방 웹사이트

USWDS의 출발점은 2013년 10월 HealthCare.gov의 개설 실패입니다. 건강보험 가입을 받는 이 사이트는 문을 열자마자 무너졌고, 정부가 디지털 서비스를 만드는 방식 자체가 도마에 올랐습니다.[1]

그 수습 과정에서 정부 안에 기술 조직 둘이 생겼습니다.

- **18F**: 2014년 3월 19일, 연방 조달청(GSA) 안에 만든 디지털 컨설팅 팀입니다. 이름은 GSA 본부가 있는 18번가 F에서 따왔습니다.[2]
- **USDS(미국 디지털 서비스)**: 2014년 8월 11일, 대통령 지시로 백악관 산하에 만든 조직입니다.[3]

두 조직이 부처와 일하며 부딪힌 문제는 한 사이트의 장애만이 아니었습니다. 부처마다 웹사이트를 따로 만들다 보니 모양도 동작도 제각각이었고, 시민은 어느 사이트가 진짜 정부 사이트인지도 알기 어려웠습니다. 버튼 하나, 입력란 하나를 부처마다 처음부터 다시 만들고 있었습니다.

## USWDS의 탄생

2015년 9월 28일, 18F와 USDS는 함께 「Draft U.S. Web Design Standards」를 공개했습니다. 연방 웹사이트가 같이 쓸 수 있는 화면 부품과 시각 스타일을 모은 오픈소스 묶음이었고, 이름에 「Draft(초안)」가 붙어 있듯 처음에는 의견을 받아 고쳐 가는 초안이었습니다.[4]

목표는 부처마다 버튼 · 입력란 · 글꼴 · 색을 다시 만들지 않게 하는 것이었습니다. 2016년 4월에는 열 개가 넘는 사이트가 이 부품을 쓰고 있었고[5], 2017년 2월 1.0을 내면서 「Draft」를 떼었습니다. 1.0 발표는 스스로를 「믿을 수 있고, 접근 가능하고, 일관된 디지털 정부 서비스를 빠르게 만들게 돕는」 디자인 지침과 코드의 묶음이라고 소개했습니다.[6]

이 문장의 세 낱말, 믿을 수 있음 · 접근성 · 일관성이 이후 USWDS가 내린 결정의 기준이 됩니다. 색 등급 체계는 이 가운데 접근성과 일관성을 동시에 잡으려는 장치입니다.

## 접근성은 법이다

미국 연방정부에서 웹 접근성은 권장 사항이 아니라 법적 의무입니다. 근거는 재활법(Rehabilitation Act) 508조로, 연방 기관의 정보통신 기술이 장애가 있는 사람에게도 쓸 수 있어야 한다는 조항입니다.

이 의무가 구체적인 숫자가 된 것은 2017년입니다. 미국 접근성위원회(Access Board)가 2017년 1월 18일 508조 기준을 개정하면서 WCAG 2.0의 A · AA 등급을 그대로 끌어왔고[7], 2018년 1월 18일부터 지켜야 하게 했습니다.[8] WCAG 2.0 AA에는 본문 4.5:1, 큰 글자 3:1이라는 대비 기준이 들어 있습니다.[9] 이때부터 연방 사이트의 글자색은 법이 정한 비율을 넘겨야 했습니다.

2018년 12월 20일에는 21세기 통합 디지털 경험법(21st Century IDEA)이 제정됩니다. 새로 만들거나 고치는 연방 웹사이트는 508조에 따라 장애가 있는 사람도 쓸 수 있어야 하고, 일관된 모양을 갖춰야 한다는 내용입니다.[10] 공개하는 웹사이트는 연방 조달청 기술변환국(TTS)의 웹사이트 표준도 따라야 합니다.[11] 2023년 9월 22일 백악관 예산관리실(OMB)의 지침 M-23-22는 일관된 모양을 위해 USWDS를 쓰라고 못 박았습니다.[12]

정리하면 연방 웹사이트는 두 가지를 동시에 지켜야 했습니다. 모두 같은 모양이어야 하고, 모든 글자가 대비 기준을 넘어야 합니다. 그런데 색을 고르는 사람은 수많은 부처의 수많은 디자이너였습니다.

## 색 등급과 매직넘버가 들어온 때

색 등급 체계는 2019년 USWDS 2.0과 함께 들어왔습니다. 2.0을 소개한 Digital.gov 글은 새 색 체계가 「접근 가능한 색 짝을 고르는 일을 간단하고 예측 가능하게」 만든다고 설명합니다.[13]

방식은 이렇습니다.

- **등급(grade)**: 모든 색에 0(순수한 흰색)부터 100(순수한 검정)까지의 숫자를 붙입니다. 색상마다 5부터 90까지 등급을 두고, 각 등급은 상대 휘도의 정해진 범위를 따릅니다.[14]
- **매직넘버**: 두 색의 등급 차이입니다. 40 이상이면 큰 글자 AA, 50 이상이면 본문 AA, 70 이상이면 본문 AAA를 만족합니다.[15]

앞 절의 문제에 대입해 보면 이 설계의 이유가 보입니다. 대비를 확인하려면 원래는 두 색의 휘도를 구해 나누는 계산이 필요합니다. 등급을 쓰면 토큰 이름만 보고 뺄셈 한 번으로 끝납니다. `blue-60` 글자를 `gray-5` 바탕에 올리면 차이가 55이니 본문 AA입니다. 대비 계산기를 열지 않아도, 색상이 무엇이든 마찬가지입니다.

수많은 부처의 디자이너가 각자 색을 골라도 법이 요구하는 대비를 지키게 하는 것, 그것이 색을 숫자로 바꾼 이유입니다. 색 선택의 자유는 남기고, 접근성 판정만 규칙으로 묶은 것입니다.

## 연대표

![법이 대비를 요구한 뒤 1년 3개월 만에 USWDS는 색을 숫자로 바꿨다](https://klcubedutyfree-code.github.io/color-grade-series/images/timeline.png)

*아래 주석의 발표일 기준 · USWDS 1.0은 2017년 2월(정확한 날짜는 표시하지 않음)*

조직이 생기고(2014), 디자인 시스템이 나오고(2015), 법이 대비 기준을 정한 뒤(2018) 색이 숫자가 됐습니다(2019).

## 맺으며

USWDS의 색 등급은 미적 취향이 아니라 행정의 필요에서 나왔습니다. 제각각인 사이트를 하나로 묶고, 법이 정한 대비를 누구나 계산 없이 지키게 하려는 것이었습니다. 그 숫자가 왜 흰색 쪽에서는 느리고 검정 쪽에서는 가파르게 커지는지는 다음 글 [색 단계 숫자는 왜 검정 쪽에서 가팔라질까](https://klcubedutyfree-code.github.io/color-grade-series/02-grade-curve.html)에서 다룹니다.

## 주석

원문은 영어 그대로 옮겼습니다. 18F 사이트는 2025년에 닫혀서 인터넷 아카이브(Wayback Machine) 사본으로 걸었습니다.

1. "HeatlhCare.gov crashed upon its October 2013 launch" (원문 철자 그대로) — [GovTech, What Is 18F?](https://www.govtech.com/civic/What-is-18F.html)
2. "GSA officially launched 18F on March 19, 2014. The name is an abbreviation for the intersection of 18th and F Streets" — [TTS Handbook, 18F history and values (아카이브)](https://web.archive.org/web/2024/https://handbook.tts.gsa.gov/18f/history-and-values/)
3. "On August 11, 2014, the President directed … the creation of the U.S. Digital Service" — [백악관 아카이브, Impact Report (2016-08-09)](https://obamawhitehouse.archives.gov/the-press-office/2016/08/09/impact-report-transforming-government-services-through-technology-and)
4. "This project was a collaboration between 18F and the U.S. Digital Service (USDS)." · "common UI components and visual styles for websites" · "We will use your input to improve the standards" — [18F, Introducing the U.S. Web Design Standards (2015-09-28, 아카이브)](https://web.archive.org/web/2024/https://18f.gsa.gov/2015/09/28/web-design-standards/)
5. "over a dozen websites have used components of the Draft U.S. Web Design Standards" — [18F, Three teams using the Draft Standards (2016-04-05, 아카이브)](https://web.archive.org/web/2024/https://18f.gsa.gov/2016/04/05/three-teams-using-the-draft-us-web-design-standards-talk-about-their-experiences/)
6. "help government developers quickly create trustworthy, accessible, and consistent digital government services. Last month, we announced the 1.0 release" — [18F, U.S. Web Design Standards releases version 1.0 (2017-03-13, 아카이브)](https://web.archive.org/web/2024/https://18f.gsa.gov/2017/03/13/us-web-design-standards-releases-version-10/)
7. "Electronic content shall conform to Level A and Level AA Success Criteria and Conformance Requirements in WCAG 2.0" (E205.4) — [U.S. Access Board, ICT Standards and Guidelines](https://www.access-board.gov/ict/) · 고시: [Federal Register (2017-01-18)](https://www.federalregister.gov/documents/2017/01/18/2017-00395/information-and-communication-technology-ict-standards-and-guidelines)
8. "compliance with the section 508-based standards is not required until January 18, 2018." — [U.S. Access Board, ICT Standards and Guidelines](https://www.access-board.gov/ict/)
9. "The baseline AA contrast standard is 4.5:1 for most text and 3:1 for large text" — [USWDS, Color overview](https://designsystem.digital.gov/design-tokens/color/overview/)
10. Sec. 3(a)(1) "is accessible to individuals with disabilities in accordance with section 508" · Sec. 3(a)(2) "has a consistent appearance" — [Public Law 115-336, 21st Century IDEA (2018-12-20)](https://www.congress.gov/115/plaws/publ336/PLAW-115publ336.htm)
11. Sec. 3(e) "shall be in compliance with the website standards of the Technology Transformation Services of the General Services Administration" — [Public Law 115-336](https://www.congress.gov/115/plaws/publ336/PLAW-115publ336.htm)
12. "Agencies should use the United States Web Design System (USWDS) to ensure a consistent appearance across public-facing websites" — [OMB M-23-22 (2023-09-22), PDF](https://bidenwhitehouse.archives.gov/wp-content/uploads/2023/09/M-23-22-Delivering-a-Digital-First-Public-Experience.pdf)
13. "The USWDS 2.0 color system makes it simple and predictable to pick accessible color pairs." — [Digital.gov, Introducing USWDS 2.0 (2019-04-08)](https://digital.gov/2019/04/08/introducing-uswds-2/)
14. "USWDS uses a 100-point scale … where 0 is pure white and 100 is pure black" · "each grade conforms to a specific range of values for relative luminance" — [USWDS, Color overview](https://designsystem.digital.gov/design-tokens/color/overview/)
15. "A magic number of 40+ results in WCAG 2.0 AA Large Text contrast" · "50+ results in WCAG 2.0 AA contrast" · "70+ results in WCAG 2.0 AAA contrast" — [USWDS, Color overview](https://designsystem.digital.gov/design-tokens/color/overview/)
