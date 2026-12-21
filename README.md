# UI Design · 0.5
하나의 [스킬](ui-design/SKILL.md)에서 UX 8개, 디자인 10개, 모션 10개의 책임을 구분합니다. ui-design 폴더를 통째로 사용하세요. 일반 사용에는 추가 패키지와 외부 연결이 필요 없습니다.

개발자용 자료 검사는 저장소 루트에서 Python 3으로 실행합니다.

```sh
python3 ui-design/scripts/select.py U04 D03
python3 ui-design/scripts/select.py --check
```

첫 명령은 입력 검증과 색상 기준만 출력합니다. 두 번째는 책임 표와 참조 관계를 검사합니다. 실제 화면 검증은 [QC](ui-design/references/qc.md)를 따릅니다.


## 0.2 지식 자료
[판단 기준 28건](ui-design/references/guidance.tsv) · [참고 자료 12건](ui-design/references/sources.tsv) · [적용 예시 10건](ui-design/references/patterns.md) · [팔레트 30종](ui-design/references/palettes.tsv)

팔레트는 Radix의 색 역할 구분과 Tailwind 계열을 참고해 자체 조합했다. 용도는 예시다. 불투명 sRGB에서 본문과 강조색을 배경 및 표면과 각각 대조하고, 버튼 글자와 강조색도 대조한다. 상태별 색과 실제 렌더링은 별도 검증한다.

```sh
python3 ui-design/scripts/select.py D03 P29 P30
python3 ui-design/scripts/select.py M01 M10
python3 tests/check.py
```

## 0.5 빠른 시작

대화에서 “업무 대시보드 만들어줘”라고 요청하면 실행 AI가 내장 선택지를 제시합니다. 파일을 직접 다루려면 [studio.html](ui-design/assets/studio.html)을 저장한 뒤 브라우저로 여세요. 단독으로 동작합니다.

[12개 프리셋과 분류표](ui-design/references/studio.md)에서 시작합니다. 스타일 20개, 배치 15개, 팔레트 30개, 구성 요소 예제 100개, 움직임 효과 50개와 끄기를 제공합니다. 추천 목록 외에 전체 보기와 검색을 지원합니다. 프로젝트 변경 시 직접 선택한 값은 유지됩니다. 다른 후보, 비슷한 후보, 선택 목록, 변경 취소와 나머지 추천을 지원합니다. 추천은 현재 선택에 따른 규칙 기반 기본값입니다. 직접 고른 항목은 유지하며 해당 단계의 추천 적용으로 잠금을 해제합니다. 건너뛰기는 현재 상태를 유지합니다.

HTML은 예시 데이터가 포함된 독립 화면입니다. 설정 저장은 같은 디자인의 JSON을 만듭니다. 샘플 업무 변경은 저장되지 않습니다. 다른 서비스의 화면과 실제 데이터 연결은 실행 AI가 담당합니다.

개발자용 tests/offline.py는 Playwright와 Chromium이 있는 환경에서 실행합니다. 팔레트 원본을 바꿀 때는 HTML의 PALETTE 배열도 함께 갱신하세요.

## 선택과 검증
레이아웃 6개, 스타일 8개, 팔레트 10개, 구성 요소 8개, 모션 6개를 먼저 비교합니다. 프로젝트와 무관하게 직접 선택한 단계는 고정합니다. 추천 적용은 해당 단계만 해제하며, 변경 이력에서 직전 결정을 되돌릴 수 있습니다. 자연어 주문은 대화에서 처리합니다.

미리보기와 설정을 대조해 불일치 시 저장을 차단합니다. 버전 3의 locked에는 고정한 단계가 기록됩니다. 이 검사는 내장 선택 화면의 생성 결과에 적용됩니다. 대화에서 별도로 구현한 페이지는 선택 기록과 실제 렌더링을 다시 비교합니다.

근태 대시보드 비교 예시는 [A–C](ui-design/assets/attendance-layouts.png)와 [D–F](ui-design/assets/attendance-extra.png) 두 장입니다. scripts/preview.py에 --extra를 추가하면 두 번째 세트를 내보냅니다.
