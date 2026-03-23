import sqlite3
import pandas as pd
import os

def init_db():
    print("开始将 data.xlsx 导入 SQLite 数据库...")
    
    if not os.path.exists('data.xlsx'):
        print("错误: data.xlsx 不存在！请先运行 create_full_data.py")
        return

    # 读取 Excel
    df = pd.read_excel('data.xlsx')
    
    # 填充空值
    df = df.fillna('')
    
    # 连接 SQLite 数据库 (如果不存在会自动创建)
    conn = sqlite3.connect('buildings.db')
    
    # 将 DataFrame 写入数据库中的 'buildings' 表，如果表存在则替换
    df.to_sql('buildings', conn, if_exists='replace', index=False)
    
    # 创建索引以加速查询
    cursor = conn.cursor()
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_province ON buildings (省份)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_type ON buildings (类型)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_dynasty ON buildings (朝代)")
    
    # ================= 新增：官方文保链接数据 =================
    official_links = [
        {"名称": "国家文物局", "类别": "国家级官方机构", "描述": "主管全国文物保护、管理和利用工作，提供权威的全国重点文物保护单位名录及政策法规。", "链接": "http://www.ncha.gov.cn/", "图标": "🏛️"},
        {"名称": "中国文化遗产研究院", "类别": "国家级科研机构", "描述": "国家级文化遗产保护、研究机构，主要从事古代建筑、石窟寺等保护工程与基础研究。", "链接": "http://www.cach.org.cn/", "图标": "📜"},
        {"名称": "故宫博物院", "类别": "世界文化遗产", "描述": "中国最大的古代文化艺术博物馆，代表了明清建筑的最高成就，提供丰富的数字文保资源。", "链接": "https://www.dpm.org.cn/", "图标": "🏯"},
        {"名称": "敦煌研究院", "类别": "世界文化遗产", "描述": "负责莫高窟、麦积山石窟等石窟寺及相关文物的保护、研究与弘扬，数字敦煌的先行者。", "链接": "https://www.dha.ac.cn/", "图标": "🐪"},
        {"名称": "中国古迹遗址保护协会(ICOMOS China)", "类别": "专业学术团体", "描述": "国际古迹遗址理事会的中国国家委员会，推动中国文化遗产保护与国际接轨。", "链接": "http://www.icomoschina.org.cn/", "图标": "🌍"},
        {"名称": "清华大学建筑学院 - 建筑历史与文物保护研究所", "类别": "顶尖学术机构", "描述": "由梁思成先生创办，中国建筑史研究与文物建筑保护领域的学术重镇。", "链接": "https://www.arch.tsinghua.edu.cn/", "图标": "🎓"},
        {"名称": "数字圆明园", "类别": "数字复原项目", "描述": "依托现代数字技术，虚拟复原清代圆明园全盛时期的建筑与景观，极具科技与文化结合价值。", "链接": "http://www.yuanmingyuanpark.cn/", "图标": "💻"},
        {"名称": "布达拉宫官方网站", "类别": "世界文化遗产", "描述": "西藏古代宫堡建筑群的杰出代表，提供布达拉宫的建筑解析与线上预约保护动态。", "链接": "http://www.potalapalace.cn/", "图标": "🏔️"}
    ]
    
    links_df = pd.DataFrame(official_links)
    links_df.to_sql('official_links', conn, if_exists='replace', index=False)
    # =========================================================

    # 验证导入结果
    cursor.execute("SELECT COUNT(*) FROM buildings")
    count_b = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM official_links")
    count_l = cursor.fetchone()[0]
    
    conn.commit()
    conn.close()
    
    print(f"成功导入 {count_b} 条建筑数据 和 {count_l} 条官方链接 到 buildings.db")

if __name__ == "__main__":
    init_db()