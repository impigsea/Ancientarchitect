import sqlite3
import json
import os

def export_db_to_json():
    print("开始将数据库内容导出为静态 JSON 文件...")
    
    if not os.path.exists('buildings.db'):
        print("错误: buildings.db 不存在！请先运行 init_db.py")
        return

    conn = sqlite3.connect('buildings.db')
    conn.row_factory = sqlite3.Row
    
    # 创建 data 目录用于存放静态 JSON
    os.makedirs('data', exist_ok=True)
    
    # 1. 导出 buildings 数据
    buildings = conn.execute("SELECT * FROM buildings").fetchall()
    buildings_list = [dict(row) for row in buildings]
    with open('data/buildings.json', 'w', encoding='utf-8') as f:
        json.dump(buildings_list, f, ensure_ascii=False, indent=2)
    print(f"✅ 成功导出 {len(buildings_list)} 条建筑数据到 data/buildings.json")
    
    # 2. 导出 official_links 数据
    links = conn.execute("SELECT * FROM official_links").fetchall()
    links_list = [dict(row) for row in links]
    with open('data/official_links.json', 'w', encoding='utf-8') as f:
        json.dump(links_list, f, ensure_ascii=False, indent=2)
    print(f"✅ 成功导出 {len(links_list)} 条链接数据到 data/official_links.json")

    conn.close()

if __name__ == "__main__":
    export_db_to_json()