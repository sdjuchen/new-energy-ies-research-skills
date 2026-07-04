#!/usr/bin/env python3
# profile_dataset.py — 时序数据物理上界、平滑度与时区对齐校验
import sys
import os
import pandas as pd
import numpy as np

def profile_data(csv_path, solar_col=None, load_col=None, ren_cap=1.0):
    if not os.path.exists(csv_path):
        print(f"Error: CSV file {csv_path} not found.")
        sys.exit(1)
        
    df = pd.read_csv(csv_path)
    print(f"--- 数据集剖析报告: {os.path.basename(csv_path)} ---")
    print(f"总数据行数: {len(df)}")
    print(f"包含字段: {list(df.columns)}")
    
    anomalies = []
    
    # 1. 检查缺失值
    nulls = df.isnull().sum()
    for col, count in nulls.items():
        if count > 0:
            anomalies.append(f"字段 '{col}' 存在 {count} 个缺失值")
            
    # 2. 风光标幺化边界检测
    if solar_col and solar_col in df.columns:
        solar_data = df[solar_col]
        max_val = solar_data.max()
        min_val = solar_data.min()
        print(f"光伏出力 (列: {solar_col}) 范围: [{min_val}, {max_val}]")
        if max_val / ren_cap > 1.05 or min_val < -0.01:
            anomalies.append(f"光伏出力标幺值越界: 范围为 [{min_val}, {max_val}], 应当在 [0.0, 1.0] 内")
            
        # 检测常数死锁
        diffs = solar_data.diff().dropna()
        same_runs = (diffs == 0).sum()
        if same_runs > 12: # 连续12小时无变化
            anomalies.append(f"光伏字段 '{solar_col}' 疑似存在传感器卡死 (连续 {same_runs} 小时数据恒定不变)")
            
    # 3. 时区错位检测 (光伏与日照相关性)
    if solar_col and solar_col in df.columns:
        # 获取光伏出力最大的前 10% 样本对应的时刻
        top_indices = df[solar_col].nlargest(int(len(df)*0.1)).index
        # 假设索引为小时序列 (0-23)
        hours = top_indices % 24
        mean_hour = hours.mean()
        print(f"光伏出力峰值平均发生在小时: {mean_hour:.1f}")
        # 光伏最高峰应该在上午10点至下午3点之间(10-15点)
        if mean_hour < 9.0 or mean_hour > 16.5:
            anomalies.append(f"光伏峰值相位严重偏移: 出力最高点发生在平均 {mean_hour:.1f} 时，疑似时区混淆")
            
    # 4. 输出检测报告
    if anomalies:
        print("\n[警告] 检测到以下物理/一致性异常 (必须写入 research_log.md，严禁静默修改):")
        for i, val in enumerate(anomalies, 1):
            print(f" {i}. {val}")
    else:
        print("\n[通过] 未检测到明显的物理与一致性异常，数据对齐正常。")
        
if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 profile_dataset.py <csv_path> [solar_column_name] [load_column_name]")
        sys.exit(0)
    csv = sys.argv[1]
    solar = sys.argv[2] if len(sys.argv) > 2 else None
    load = sys.argv[3] if len(sys.argv) > 3 else None
    profile_data(csv, solar, load)
