
from pydantic import BaseModel, Field  # ✅ 两个都从 pydantic 拿


class ReservedInfo(BaseModel):
    """预定信息."""

    order_id: str = Field(description="预定ID")
    title: str = Field(description="预定的房源标题")
    phone_number: str = Field(description="预定电话")

    price: float | None = Field(default=None, description="预定的房源价格,单位元/月")
    intro: str | None = Field(
        default=None, description="预定的房源介绍"
    )  # 原来是 float
    city_name: str | None = Field(
        default=None, description="预定的房源城市"
    )  # 原来是 float
    region_name: str | None = Field(
        default=None, description="预定的房源区/县"
    )  # 原来是 float


class UserPreferences(BaseModel):  # 顺手把拼写修一下
    """用户偏好数据."""

    budget_min: float | None = Field(default=None, description="用户最低预算,单位元/月")
    budget_max: float | None = Field(default=None, description="用户最高预算,单位元/月")
    reserved_info: list[ReservedInfo] | None = Field(
        default=None, description="预定过的房源列表"
    )
