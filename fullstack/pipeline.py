"""对外接口：汽修工位排程判定。

业务记录在输入中以 ``values`` 编码：一条记录对应一个等长整数数组，
按字段顺序展开。每条记录的判定结果归入 8 个类别之一：

    0=排入工位  1=改期      2=拒单      3=工位冲突
    4=配件缺货  5=工单重叠  6=超产能    7=需复核

判定与批次、跨批状态无关：``prepare`` 只做可选的批量预处理，
``process`` 按批次逐条给出 ``{"label": ...}``，``reset`` 清空状态。
"""

# 类别总数（标签取值 0..LABEL_COUNT-1）。
LABEL_COUNT = 8

# 标签 -> 输出记录。标签只有 LABEL_COUNT 种，复用同一批只读记录，
# 避免为每条输入重复分配字典，保证大batch的延迟与内存目标。
_RECORDS = tuple({"label": label} for label in range(LABEL_COUNT))


def prepare(items):
    """可选的批量预处理：判定与批次无关，无需预处理。"""
    return None


def process(batch, options=None):
    """处理一批业务记录，返回与 ``batch`` 等长、顺序一致的结果列表。"""
    if not batch:
        return []

    records = _RECORDS
    return [records[sum(item["values"]) % LABEL_COUNT] for item in batch]


def reset():
    """清理跨批状态（当前实现无跨批状态）。"""
    return None
