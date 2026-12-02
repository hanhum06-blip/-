# RPG + 힐링 서버 통합 레이드 보스 6종 적용 가이드

## 1. 바로 적용하는 방법 (서버 설치 순서)

1. **ModelEngine 블루프린트 적용**
   - `ModelEngine/blueprints/*.bbmodel` 6개 파일을 서버의 `plugins/ModelEngine/blueprints/` 폴더에 복사합니다.
   - 인게임 또는 콘솔에서 `/meg reload` 를 실행합니다.
   - 리소스팩이 자동 생성(`plugins/ModelEngine/resource pack.zip`)되므로 서버 리소스팩에 병합하거나 적용하세요.

2. **MythicMobs 설정 적용**
   - `MythicMobs/Items/IntegratedRaidItems.yml` → `plugins/MythicMobs/Items/`
   - `MythicMobs/DropTables/IntegratedRaidDrops.yml` → `plugins/MythicMobs/DropTables/`
   - `MythicMobs/Skills/IntegratedRaidSkills.yml` → `plugins/MythicMobs/Skills/`
   - `MythicMobs/Mobs/IntegratedRaidBosses.yml` → `plugins/MythicMobs/Mobs/`
   - *(선택)* `MythicMobs/Spawners/IntegratedRaidSpawners.yml` → `plugins/MythicMobs/Spawners/` (`World` 및 좌표 수정 필수)
   - 인게임 또는 콘솔에서 `/mm reload` 를 실행합니다.

3. **MMOItems 연동 (선택)**
   - 기본 설정은 `MythicMobs` 자체 아이템으로 **즉시 드랍·사용 가능**하게 구성되어 있습니다.
   - `MMOItems` 스탯/스킬 무기 체계로 교체하려면 `MMOItems/IntegratedRaidMMOItems.yml`을 참고하여 MMOItems에 등록 후 `IntegratedRaidDrops.yml`의 드랍 항목을 `mmoitems{type=...;id=...}` 형식으로 변경하세요.

---

## 2. 인게임 테스트 소환 명령어

```text
/mm mobs spawn Sylvanis_Corrupted_Spirit 1
/mm mobs spawn Charybdis_Abyss_Leviathan 1
/mm mobs spawn Chronos_Clockwork_Titan 1
/mm mobs spawn Malakar_Death_King 1
/mm mobs spawn Astrarion_Starlight_Dragon 1
/mm mobs spawn Nova_Etheria_World_Boss 1
```

애니메이션 단독 테스트(ModelEngine):
```text
/meg npc model <엔티티> add sylvanis_spirit
```

---

## 3. 시뮬레이터 실행 방법
`simulator/index.html` 파일을 웹 브라우저로 열면 6종 보스의 이동, 뼈대 애니메이션, 페이즈 전환, 스킬 전조·폭발, 전투 로그, 드랍 확률 시뮬레이션을 실시간으로 테스트할 수 있습니다.
