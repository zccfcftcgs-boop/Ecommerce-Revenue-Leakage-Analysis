# Ecommerce-Revenue-Leakage-Analysis
电商履约漏损与收入暴露雷达 (Python + MySQL + Tableau)
# 电商履约异常与收入暴露雷达 (E-commerce Revenue Leakage Radar)

## 📖 项目背景
本项目基于真实的电商订单流水（约 10000 条记录），利用 Python、MySQL 和 Tableau 构建了一套“发现漏损 -> 归因定位 -> 规则预警 -> ROI决策”的完整业务风控闭环。旨在帮助电商企业精准拦截退款损失，优化客服与风控资源分配。

## 🛠️ 技术栈
*   **数据处理**：Python (Pandas, Numpy)
*   **数据库**：MySQL (CTE, 窗口函数, CASE WHEN 规则引擎)
*   **数据可视化**：Tableau (参数化动态模拟、散点图、交互式 Dashboard)

## 💡 核心业务洞察
1.  **漏损归因**：通过帕累托分析（Pareto），定位平台的核心漏损源为“退货”。且通过散点图发现，该平台呈现**全额退款**特征（一旦退款即 100% 本金损失）。
2.  **风控规则建模**：编写 SQL `CASE WHEN` 构建“业务规则评分卡”，结合订单金额与地理属性（偏远地区）将订单划分为高、中、低风险。
3.  **ROI 决策模拟**：通过 Tableau 搭建动态参数模拟器，测算假设风控团队干预能挽回 10% 的高风险订单，可直接为平台减少约 8800 万的收入暴露，输出高优先级拦截清单。

## 📊 可视化看板预览
![Dashboard](ecommerce_dashboard.png)
