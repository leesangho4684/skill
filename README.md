# UI Design · 0.1
하나의 [스킬](ui-design/SKILL.md)에서 UX 8개, 디자인 10개, 모션 10개의 책임을 구분합니다. ui-design 폴더를 통째로 사용하세요. Python 3 표준 라이브러리만 사용하며 외부 서비스 연결은 필요 없습니다.

저장소 루트에서 실행합니다.

```sh
python3 ui-design/scripts/select.py U04 D03
python3 ui-design/scripts/select.py --check
```

첫 명령은 입력 검증과 색상 기준만 출력합니다. 두 번째는 책임 표와 참조 관계를 검사합니다. 실제 화면 검증은 [QC](ui-design/references/qc.md)를 따릅니다.

Reusable UI Kit은 독립 저장소입니다. 이 버전에는 외부 카탈로그 동기화와 조사 기반 팔레트 모음이 포함되지 않습니다.
