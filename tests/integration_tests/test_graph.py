import pytest

from agent import builder

pytestmark = pytest.mark.anyio


@pytest.mark.langsmith
async def test_agent_simple_passthrough() -> None:
    inputs = {"changeme": "some_val"}
    res = await builder.ainvoke(inputs)
    assert res is not None
