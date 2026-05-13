def calculate_bmi(weight, height):
    """
    計算 BMI 值
    :param weight: 體重 (公斤)
    :param height: 身高 (公尺)
    :return: BMI 值
    """
    if height <= 0:
        raise ValueError("身高必須大於 0")
    return weight / (height ** 2)

def get_health_advice(bmi):
    """
    根據 BMI 值提供健康建議
    :param bmi: BMI 值
    :return: 健康建議
    """
    if bmi < 18.5:
        return "體重過輕，建議增加營養攝取。"
    elif 18.5 <= bmi < 24.9:
        return "體重正常，請繼續保持。"
    elif 25 <= bmi < 29.9:
        return "體重過重，建議適當運動與控制飲食。"
    else:
        return "肥胖，建議諮詢醫生並制定減重計畫。"

if __name__ == "__main__":
    try:
        weight = float(input("請輸入您的體重 (公斤): "))
        height = float(input("請輸入您的身高 (公尺): "))
        bmi = calculate_bmi(weight, height)
        print(f"您的 BMI 值為: {bmi:.2f}")
        print(get_health_advice(bmi))
    except ValueError as e:
        print(f"輸入錯誤: {e}")