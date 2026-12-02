# RPG + 힐링 서버 통합 레이드 보스 6종 설계서 (v1.0)

> 대상 환경: Minecraft Paper/Purpur (1.20.4 ~ 1.21.x) + **MythicMobs** (5.6+) + **ModelEngine R4** + **MMOItems** (선택 연동)

---

## 1. 기획 의도: "평화와 심연이 만나는 통합 레이드"
힐링/생활 유저(농사·낚시·요리·하우징)와 RPG 유저(전투·장비 파밍)가 **하나의 레이드 콘텐츠**에서 시너지를 내도록 설계했습니다.
- **전투 메커니즘**: 정통 판타지 대형 보스(드래곤, 죽음의 왕, 타이탄, 여신)와 타락한 자연 정령이 등장하며, 모든 보스는 **전조(Telegraph) → 발동 → 후딜/기믹 파훼** 구조를 따릅니다.
- **힐링/생활 연계**: 보스 패턴 중 정화/치유 장판·버프 파편·생활 재료 보상·서버 전체 버프 아이템이 포함되어 비전투 성향 유저도 서포터/생활 보상 파밍 목적으로 즐겁게 참여할 수 있습니다.

---

## 2. 보스 6종 총람

| 티어 | 보스명 (내부 ID) | 컨셉 / 크기 | 핵심 이동·모션 | 페이즈 & 핵심 기믹 | 대표 드랍 (RPG / 힐링) |
|---|---|---|---|---|---|
| **T1** | **실바니스** (`Sylvanis_Corrupted_Spirit`) | 타락한 세계수 수호정령 (4.2B) | 부유 순찰, 덩굴 돌진, 후퇴 도약 | 50% 정화 페이즈, **포자 개화**, **생명의 핵** 정화 기믹 | 실바니스 가시 지팡이 / 황금 만드라고라 씨앗, 세계수 분재 |
| **T2** | **카리브디스** (`Charybdis_Abyss_Leviathan`) | 심연의 포식 레비아탄 (9.0B 다관절) | S-커브 다관절 유영, 선회 후 급돌진 | 50% 광란, **마엘스트롬 흡인**, **관통 수압 브레스**, 아귀 소환 | 레비아탄 송곳니 단검 / 황금 낚시 릴, 심해 진주 횟감, 미니 어항 |
| **T3** | **크로노스-IX** (`Chronos_Clockwork_Titan`) | 태엽장치 심판관 타이탄 (5.5B) | 중장갑 보행(지면 진동), 2페 시간 도약 | 45% 오버클럭, **시간 정지 역장(안전지대 룬)**, **톱니바퀴 탄막** | 시계바늘 대검, 시간의 모래시계 / 자동 수확 허수아비, 오르골 |
| **T4** | **말라카르** (`Malakar_Death_King`) | 영원한 밤의 죽음의 왕 (4.8B) | 유령 활공, 망령 점멸(후방 이동) | 40% 리치 각성, **죽음의 낙인(산개/해제)**, **뼈 기사 무적 보호막** | 말라카르 영혼 낫, 부서진 왕관 / 유령 호박 랜턴, 망령 고양이 펫 |
| **T5** | **아스트라리온** (`Astrarion_Starlight_Dragon`) | 별빛과 잿빛의 고룡 (14B 날개폭) | 사족 보행 + 비상 활공 폭격 | 50% 일식 공중 무적(수정 파괴 추락), **성운 브레스**, **유성우(별빛 파편 버프)** | 아스트라리온 용살 대검 / 아기 용 펫 알, 별빛 온실 유리, 성운 별사탕 |
| **T6** | **노바-에테리아** (`Nova_Etheria_World_Boss`) | 공허와 생명의 여신 (6.5B 천체날개) | 공중 호버링 + 별자리 워프 | 60%/25% 3페이즈, **이원성의 심판(빛/공허 속성 장판)**, **초신성 보호막 저지** | 초월 인장, 성검·지팡이 선택 상자 / 전서버 30분 풍작 씨앗, 천체 날개 |

---

## 3. 폴더 및 적용 파일 구조
```
몬스터 작업/
├── DESIGN_GUIDE.md                       # 본 설계 문서
├── README.md                             # 서버 적용 방법 & 명령어 가이드
├── ModelEngine/
│   └── blueprints/                       # plugins/ModelEngine/blueprints/ 에 그대로 복사
│       ├── sylvanis_spirit.bbmodel
│       ├── charybdis_leviathan.bbmodel
│       ├── chronos_titan.bbmodel
│       ├── malakar_deathking.bbmodel
│       ├── astrarion_dragon.bbmodel
│       └── nova_etheria.bbmodel
├── MythicMobs/                           # plugins/MythicMobs/ 에 그대로 복사
│   ├── Mobs/IntegratedRaidBosses.yml
│   ├── Skills/IntegratedRaidSkills.yml
│   ├── DropTables/IntegratedRaidDrops.yml
│   ├── Items/IntegratedRaidItems.yml
│   └── Spawners/IntegratedRaidSpawners.yml
├── MMOItems/                             # (선택) MMOItems 연동용 템플릿
│   └── IntegratedRaidMMOItems.yml
└── simulator/                            # 로컬에서 바로 실행 가능한 웹 시뮬레이터 + 검증 스크립트
    ├── index.html
    └── validate_and_sim.py
```
