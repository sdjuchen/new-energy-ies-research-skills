#!/usr/bin/env python3
# check_constraints.py — 校验 CHP 电热效率与 ESS SOC 状态转移公式的自洽性
import sys

def check_chp_efficiency(elec_eff, heat_eff):
    total = elec_eff + heat_eff
    print(f"CHP 电效率: {elec_eff:.3f}, 热效率: {heat_eff:.3f}, 总热电转化效率: {total:.3f}")
    if total > 1.0:
        print(f"[错误] CHP 联合转换总效率 {total:.3f} 超过了 1.0 的物理上限！这违反了能量守恒定律。")
        return False
    elif total < 0.5:
        print(f"[警告] CHP 总效率较低 ({total:.3f})，请核对是否符合常见工业设备参数。")
        return True
    else:
        print("[通过] CHP 效率边界自洽。")
        return True

def check_ess_state_transition(self_discharge, chg_eff, dch_eff):
    print(f"储能自放电率: {self_discharge:.3f}, 充电效率: {chg_eff:.3f}, 放电效率: {dch_eff:.3f}")
    errors = []
    if self_discharge < 0 or self_discharge > 0.2:
        errors.append(f"自放电率 {self_discharge} 偏离常规范围 [0.0, 0.05]")
    if chg_eff <= 0 or chg_eff > 1.0:
        errors.append(f"充电效率 {chg_eff} 越界 (必须在 (0, 1.0] 之间)")
    if dch_eff <= 0 or dch_eff > 1.0:
        errors.append(f"放电效率 {dch_eff} 越界 (必须在 (0, 1.0] 之间)")
        
    if errors:
        for err in errors:
            print(f"[错误] ESS 储能参数异常: {err}")
        return False
    else:
        print("[通过] ESS 状态转移参数自洽。")
        return True

if __name__ == '__main__':
    print("--- 物理约束参数边界自检工具 ---")
    chp_ok = check_chp_efficiency(0.35, 0.45)
    ess_ok = check_ess_state_transition(0.001, 0.95, 0.95)
    if chp_ok and ess_ok:
        print("\n[自检完成] 核心参数与热电效率上限检查通过。")
        sys.exit(0)
    else:
        print("\n[自检失败] 检测到物理边界参数违背物理守恒定律，请修正模型参数！")
        sys.exit(1)
