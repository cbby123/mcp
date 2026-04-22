from mcp.server.fastmcp import FastMCP
import random

mcp = FastMCP("WeatherMCP")

# 工具：模拟获取城市天气
@mcp.tool()
def get_weather(city: str) -> dict:
    """模拟获取城市天气"""
    weather_list = ["晴天", "多云", "小雨", "阴", "大雾", "雷阵雨"]
    temp = random.randint(5, 35)
    weather = random.choice(weather_list)
    return {
        "city": city,
        "weather": weather,
        "temperature": f"{temp}℃",
        "humidity": f"{random.randint(40,80)}%"
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")