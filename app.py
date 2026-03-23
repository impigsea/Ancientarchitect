from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
# 允许跨域请求，方便前端开发
CORS(app)

DB_PATH = 'buildings.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    # 将查询结果转换为字典形式
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/buildings', methods=['GET'])
def get_all_buildings():
    """获取所有古建筑数据，可根据省份、朝代、类型过滤"""
    province = request.args.get('province')
    dynasty = request.args.get('dynasty')
    b_type = request.args.get('type')
    
    query = "SELECT * FROM buildings WHERE 1=1"
    params = []
    
    if province:
        query += " AND 省份 LIKE ?"
        params.append(f"%{province}%")
    
    if dynasty and dynasty != 'all':
        query += " AND 朝代 = ?"
        params.append(dynasty)
        
    if b_type and b_type != 'all':
        query += " AND 类型 = ?"
        params.append(b_type)
        
    conn = get_db_connection()
    buildings = conn.execute(query, params).fetchall()
    conn.close()
    
    return jsonify([dict(row) for row in buildings])

@app.route('/api/stats/global', methods=['GET'])
def get_global_stats():
    """获取全局统计数据"""
    conn = get_db_connection()
    
    # 总数
    total = conn.execute("SELECT COUNT(*) FROM buildings").fetchone()[0]
    
    # 省份数
    provs = conn.execute("SELECT COUNT(DISTINCT 省份) FROM buildings").fetchone()[0]
    
    # 类型数
    types = conn.execute("SELECT COUNT(DISTINCT 类型) FROM buildings").fetchone()[0]
    
    # 模拟计算平均年代 (这里用硬编码演示，实际可根据年代字段复杂计算)
    # 因为我们的年代字段有负数(公元前)和正数，直接在SQL里计算平均值即可
    avg_year_query = "SELECT AVG(CAST(年代 AS INTEGER)) FROM buildings WHERE 年代 != ''"
    avg_year_val = conn.execute(avg_year_query).fetchone()[0]
    current_year = 2024
    avg_history_years = int(current_year - avg_year_val) if avg_year_val else 1000

    conn.close()
    
    return jsonify({
        "total": total,
        "provinces": provs,
        "types": types,
        "avg_history_years": avg_history_years,
        "protection_ratio": 98.5
    })


@app.route('/api/official_links', methods=['GET'])
def get_official_links():
    """获取所有官方文保链接数据"""
    conn = get_db_connection()
    links = conn.execute("SELECT * FROM official_links").fetchall()
    conn.close()
    return jsonify([dict(row) for row in links])

if __name__ == '__main__':
    # 检查数据库是否存在
    if not os.path.exists(DB_PATH):
        print(f"警告: 找不到数据库文件 {DB_PATH}。请先运行 init_db.py")
    
    # 启动 Flask 服务，端口 5000
    app.run(host='0.0.0.0', port=5000, debug=True)
