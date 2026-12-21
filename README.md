# UI Design · 0.2
하나의 [스킬](ui-design/SKILL.md)에서 UX 8개, 디자인 10개, 모션 10개의 책임을 구분합니다. ui-design 폴더를 통째로 사용하세요. Python 3 표준 라이브러리만 사용하며 외부 서비스 연결은 필요 없습니다.

저장소 루트에서 실행합니다.

```sh
python3 ui-design/scripts/select.py U04 D03
python3 ui-design/scripts/select.py --check
```

첫 명령은 입력 검증과 색상 기준만 출력합니다. 두 번째는 책임 표와 참조 관계를 검사합니다. 실제 화면 검증은 [QC](ui-design/references/qc.md)를 따릅니다.

Reusable UI Kit은 독립 저장소입니다. 외부 카탈로그 자동 동기화는 아직 지원하지 않습니다.

## 0.2 지식 자료
[판단 기준 28건](ui-design/references/guidance.tsv) · [참고 자료 12건](ui-design/references/sources.tsv) · [적용 예시 10건](ui-design/references/patterns.md) · [팔레트 30종](ui-design/references/palettes.tsv)

팔레트는 Radix의 색 역할 구분과 Tailwind 계열을 참고해 자체 조합했다. 용도는 예시다. 불투명 sRGB에서 본문과 강조색을 배경 및 표면과 각각 대조하고, 버튼 글자와 강조색도 대조한다. 상태별 색과 실제 렌더링은 별도 검증한다.

```sh
python3 ui-design/scripts/select.py D03 P29 P30
python3 ui-design/scripts/select.py M01 M10
python3 tests/check.py
```
