import asyncio
from sqlalchemy import text
from config.db_conf import AsyncSessionLocal, engine


async def test_connection():
    print("正在尝试连接数据库...")
    try:
        async with AsyncSessionLocal() as session:
            result = await session.execute(text("SELECT 1"))
            val = result.scalar()
            if val == 1:
                print("✅ 数据库连接成功！")
    except Exception as e:
        print(f"❌ 数据库连接失败！\n错误信息: {e}")
    finally:
        # 在事件循环关闭前，彻底销毁引擎连接池
        await engine.dispose()

if __name__ == "__main__":
    try:
        asyncio.run(test_connection())
    except RuntimeError:
        pass
