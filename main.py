import pandas as pd
from sqlalchemy import create_engine
import numpy as np

# 1. 配置数据库 (⚠️ 记得把 your_password 换成你自己的密码)
engine = create_engine('mysql+pymysql://root:password@localhost/ecommerce_db')

# 2. 读取数据 (注意：因为文件就在当前目录下，所以直接写文件名，不要加 data/)
orders = pd.read_csv('ecommerce_orders.csv')

print("原始列名：", orders.columns.tolist())

# 3. 打印真实数据预览
print("\n真实数据预览：")
print(orders[['order_id', 'order_status', 'total_order_value', 'is_failed_order', 'is_returned', 'revenue_leakage_flag']].head())

# ================= 核心操作：计算漏损金额 =================
# 逻辑：如果 revenue_leakage_flag 是 True/1/yes，漏损金额就是订单金额，否则为 0。
orders['leakage_amount'] = np.where(
    orders['revenue_leakage_flag'].astype(str).str.lower().isin(['true', '1', 'yes']),
    orders['total_order_value'],
    0
)

# 4. 数据清洗
orders['order_status'] = orders['order_status'].astype(str).str.lower()
orders['leakage_amount'] = orders['leakage_amount'].fillna(0)
orders['coupon_code'] = orders['coupon_code'].fillna('无优惠券')

print("\n清洗后的核心数据：")
print(orders[['order_id', 'total_order_value', 'leakage_amount']].head())

# 5. 写入 MySQL
orders.to_sql('ecommerce_orders', con=engine, if_exists='replace', index=False)
print("\n✅ 电商数据清洗并导入 MySQL 完成！")