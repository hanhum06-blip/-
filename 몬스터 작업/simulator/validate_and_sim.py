import json
import os
import random
import re
import subprocess
import sys

try:
    import yaml
except ImportError:
    yaml = None

BASE = "/Users/ihanheum/Downloads/몬스터 작업"


def check_pyyaml():
    return True


def load_yaml(rel_path):
    full = os.path.join(BASE, rel_path)
    if yaml is not None:
        with open(full, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    # Stdlib Ruby YAML -> JSON fallback (zero external dependencies)
    cmd = ["ruby", "-ryaml", "-rjson", "-e", "puts JSON.generate(YAML.safe_load(File.read(ARGV[0])))", full]
    out = subprocess.check_output(cmd, text=True)
    return json.loads(out)


def validate_all():
    errors = []
    bb_dir = os.path.join(BASE, "ModelEngine/blueprints")
    models = {}
    for fname in sorted(os.listdir(bb_dir)):
        if not fname.endswith(".bbmodel"):
            continue
        mid = fname[:-8]
        with open(os.path.join(bb_dir, fname), "r", encoding="utf-8") as f:
            data = json.load(f)
        anims = {a["name"]: a for a in data.get("animations", [])}
        required = {"idle", "walk", "attack_1", "skill_1", "skill_2", "phase_shift", "death"}
        missing = required - set(anims.keys())
        if missing:
            errors.append(f"Model {mid} missing animations: {missing}")
        if not data.get("textures") or not data["textures"][0].get("source", "").startswith("data:image/png;base64,"):
            errors.append(f"Model {mid} missing valid embedded texture")
        models[mid] = {
            "cubes": len(data.get("elements", [])),
            "anims": sorted(anims.keys()),
        }

    items = load_yaml("MythicMobs/Items/IntegratedRaidItems.yml")
    drops = load_yaml("MythicMobs/DropTables/IntegratedRaidDrops.yml")
    skills = load_yaml("MythicMobs/Skills/IntegratedRaidSkills.yml")
    mobs = load_yaml("MythicMobs/Mobs/IntegratedRaidBosses.yml")
    spawners = load_yaml("MythicMobs/Spawners/IntegratedRaidSpawners.yml")
    mmo = load_yaml("MMOItems/IntegratedRaidMMOItems.yml")

    # Cross-check drop tables -> items
    for dt_name, dt in drops.items():
        for line in dt.get("Drops", []):
            item_id = line.split()[0]
            if item_id == "exp":
                continue
            if item_id not in items:
                errors.append(f"DropTable {dt_name} references missing item: {item_id}")

    # Cross-check mobs -> drops, skills, models
    for mob_id, mob in mobs.items():
        for dt_name in mob.get("Drops", []):
            if dt_name not in drops:
                errors.append(f"Mob {mob_id} references missing drop table: {dt_name}")
        for line in mob.get("Skills", []):
            m_skill = re.search(r"skill\{s=([A-Za-z0-9_]+)\}", line)
            if m_skill and m_skill.group(1) not in skills:
                errors.append(f"Mob {mob_id} references missing skill: {m_skill.group(1)}")
            m_mod = re.search(r"model\{mid=([A-Za-z0-9_]+)", line)
            if m_mod and m_mod.group(1) not in models:
                errors.append(f"Mob {mob_id} references missing bbmodel: {m_mod.group(1)}")
            m_st = re.search(r"state\{mid=([A-Za-z0-9_]+);s=([A-Za-z0-9_]+)", line)
            if m_st:
                mid, st = m_st.group(1), m_st.group(2)
                if mid not in models or st not in models[mid]["anims"]:
                    errors.append(f"Mob {mob_id} references missing model/state: {mid}/{st}")

    # Cross-check skills -> nested skills, summon mobs, model states
    for sk_name, sk in skills.items():
        for line in sk.get("Skills", []):
            for m_sub in re.finditer(r"(?:skill|onTick|onHit)=([A-Za-z0-9_]+)", line):
                sub = m_sub.group(1)
                if sub not in skills:
                    errors.append(f"Skill {sk_name} references missing sub-skill: {sub}")
            m_sum = re.search(r"summon\{type=([A-Za-z0-9_]+)", line)
            if m_sum and m_sum.group(1) not in mobs:
                errors.append(f"Skill {sk_name} summons missing mob: {m_sum.group(1)}")
            m_st = re.search(r"state\{mid=([A-Za-z0-9_]+);s=([A-Za-z0-9_]+)", line)
            if m_st:
                mid, st = m_st.group(1), m_st.group(2)
                if mid not in models or st not in models[mid]["anims"]:
                    errors.append(f"Skill {sk_name} references missing model/state: {mid}/{st}")

    # Cross-check spawners -> mobs
    for sp_name, sp in spawners.items():
        if sp.get("MobName") not in mobs:
            errors.append(f"Spawner {sp_name} references missing mob: {sp.get('MobName')}")

    return {
        "errors": errors,
        "models": models,
        "item_count": len(items),
        "drop_table_count": len(drops),
        "skill_count": len(skills),
        "mob_count": len(mobs),
        "spawner_count": len(spawners),
        "mmoitem_count": len(mmo),
    }


def roll_drops(drop_table):
    rolled = []
    for line in drop_table.get("Drops", []):
        parts = line.split()
        item_id = parts[0]
        qty_str = parts[1]
        chance = float(parts[2]) if len(parts) > 2 else 1.0
        if random.random() <= chance:
            if "-" in qty_str:
                lo, hi = map(int, qty_str.split("-"))
                qty = random.randint(lo, hi)
            else:
                qty = int(qty_str)
            rolled.append((item_id, qty))
    return rolled


def run_combat_sim():
    random.seed(42)
    mobs = load_yaml("MythicMobs/Mobs/IntegratedRaidBosses.yml")
    drops = load_yaml("MythicMobs/DropTables/IntegratedRaidDrops.yml")

    boss_profiles = [
        ("Sylvanis_Corrupted_Spirit", "실바니스", 3, 95, 0.50, ["역병 포자 개화", "속박의 덩굴 감옥", "생명의 핵 정화"]),
        ("Charybdis_Abyss_Leviathan", "카리브디스", 5, 165, 0.50, ["마엘스트롬 소용돌이", "심연의 수압 브레스", "심해의 아귀 소환"]),
        ("Chronos_Clockwork_Titan", "크로노스-IX", 6, 230, 0.45, ["시간 정지 역장", "톱니바퀴 일제사격", "오버클럭 시간 도약"]),
        ("Malakar_Death_King", "말라카르", 8, 320, 0.40, ["죽음의 낙인", "망자의 행진", "영혼 수확의 밤"]),
        ("Astrarion_Starlight_Dragon", "아스트라리온", 10, 460, 0.50, ["성운의 브레스", "유성우 낙하", "일식 공허 수정"]),
        ("Nova_Etheria_World_Boss", "노바-에테리아", 14, 680, 0.60, ["이원성의 심판", "성좌 궤도 포격", "초신성 붕괴 저지"]),
    ]

    print("\n=== 통합 레이드 6종 전투 & 드랍 시뮬레이션 (Seed=42) ===")
    for mob_id, kname, party_size, party_dps, p2_ratio, sig_skills in boss_profiles:
        max_hp = mobs[mob_id]["Health"]
        hp = max_hp
        t = 0
        p2_triggered = False
        p3_triggered = False
        events = []
        while hp > 0 and t < 300:
            t += 2
            dmg = int(party_dps * 2 * random.uniform(0.88, 1.12))
            hp = max(0, hp - dmg)
            if not p2_triggered and hp <= max_hp * p2_ratio and hp > 0:
                p2_triggered = True
                events.append(f"t={t}s P2각성({sig_skills[2]})")
            if mob_id == "Nova_Etheria_World_Boss" and not p3_triggered and hp <= max_hp * 0.25 and hp > 0:
                p3_triggered = True
                events.append(f"t={t}s P3초신성")
            if t % 14 == 0 and hp > 0:
                sk = sig_skills[(t // 14) % 2]
                events.append(f"t={t}s {sk}")
        dt_name = mobs[mob_id]["Drops"][0]
        loot = roll_drops(drops[dt_name])
        loot_str = ", ".join(f"{iid}x{q}" for iid, q in loot if iid != "exp")
        print(f"- [{kname}] HP={max_hp} | 파티 {party_size}인(DPS {party_dps}) | 처치={t}s | 이벤트: {', '.join(events[:4])}")
        print(f"  └ 획득 보상: {loot_str}")


if __name__ == "__main__":
    if not check_pyyaml():
        sys.exit(1)
    report = validate_all()
    print("=== 정합성 검증 리포트 ===")
    print(f"Models (.bbmodel): {len(report['models'])}개 -> {list(report['models'].keys())}")
    print(f"Items: {report['item_count']}개 | DropTables: {report['drop_table_count']}개 | Skills: {report['skill_count']}개 | Mobs: {report['mob_count']}개 | Spawners: {report['spawner_count']}개 | MMOItems템플릿: {report['mmoitem_count']}개")
    if report["errors"]:
        print("ERRORS FOUND:")
        for e in report["errors"]:
            print("  !", e)
        sys.exit(1)
    print("ALL CROSS-REFERENCES PASSED WITH 0 ERRORS.")
    run_combat_sim()
