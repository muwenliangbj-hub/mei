import akshare as ak
import pandas as pd

def check_rrac(symbol):
    try:
        # 获取日K线数据
        df = ak.stock_zh_a_hist(symbol=symbol, period="daily", adjust="qfq").tail(30)
        # 计算均线
        df['MA5'] = df['收盘'].rolling(window=5).mean()
        df['MA10'] = df['收盘'].rolling(window=10).mean()
        df['MA20'] = df['收盘'].rolling(window=20).mean()
        df['MA30'] = df['收盘'].rolling(window=30).mean()
        
        last = df.iloc[-1]
        ma_list = [last['MA5'], last['MA10'], last['MA20'], last['MA30']]
        
        # 计算纠缠度: (最大-最小)/股价
        dispersion = (max(ma_list) - min(ma_list)) / last['收盘']
        
        # 判定: 纠缠度<2% 且 股价在30日线上
        if dispersion < 0.02 and last['收盘'] >= last['MA30']:
            return f"【符合RRAC】纠缠度: {dispersion:.2%}"
        else:
            return f"【不符合】纠缠度: {dispersion:.2%}"
    except:
        return "代码错误或停牌"

# 测试一个你关注的代码，比如宁德时代
print("300750 分析结果:", check_rrac("300750"))
