-- ==========================================
-- 第一部分：帕累托归因分析（找出漏钱核心环节）
-- ==========================================
USE ecommerce_db;

WITH leakage_by_status AS (
    SELECT
        order_status,
        SUM(leakage_amount) AS status_leakage
    FROM ecommerce_orders
    WHERE leakage_amount > 0
    GROUP BY order_status
)
SELECT
    order_status,
    status_leakage,
    ROUND(SUM(status_leakage) * 100.0 / SUM(SUM(status_leakage)) OVER(), 2) AS leakage_pct
FROM leakage_by_status
ORDER BY status_leakage DESC;


-- ==========================================
-- 第二部分：风控评分卡视图（给订单打上风险标签）
-- ==========================================
CREATE OR REPLACE VIEW risk_scorecard AS
SELECT
    order_id,
    order_status,
    delivery_city,
    payment_method,
    total_order_value,
    leakage_amount,
    is_returned,
    CASE
        -- 规则 1：高额退货 (金额 > 2000) 且是货到付款/偏远地区
        WHEN is_returned = 'Yes' AND total_order_value > 2000 THEN 'High Risk'
        -- 规则 2：跨省/偏远地区退货 (把这里换成你数据里实际的城市名)
        WHEN is_returned = 'Yes' AND delivery_city IN ('Alaska', 'Hawaii') THEN 'High Risk'
        -- 规则 3：其他退货
        WHEN is_returned = 'Yes' THEN 'Medium Risk'
        ELSE 'Low Risk'
    END AS risk_level
FROM ecommerce_orders;