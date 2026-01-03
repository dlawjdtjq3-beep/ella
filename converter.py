#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests

def get_current_rates():
    """실시간 환율 정보 가져오기"""
    try:
        # exchangerate-api.com에서 실시간 환율 가져오기
        response = requests.get('https://api.exchangerate-api.com/v4/latest/KRW', timeout=5)
        data = response.json()
        
        # 1원당 환율을 1달러/100엔당 환율로 변환
        usd_rate = 1 / data['rates']['USD']  # 1달러 = ? 원
        jpy_rate = 100 / data['rates']['JPY']  # 100엔 = ? 원
        
        return usd_rate, jpy_rate
    except:
        return None, None

def main():
    print("=" * 50)
    print("환율 변환 프로그램")
    print("=" * 50)
    
    # 실시간 환율 정보 가져오기
    print("\n실시간 환율 정보를 가져오는 중...")
    usd_rate, jpy_rate = get_current_rates()
    
    if usd_rate and jpy_rate:
        print("\n📊 현재 실시간 환율:")
        print(f"   💵 1달러(USD) = {usd_rate:,.2f}원")
        print(f"   💴 100엔(JPY) = {jpy_rate:,.2f}원")
    else:
        print("\n⚠️  실시간 환율 정보를 가져올 수 없습니다.")
        print("   수동으로 환율을 입력해주세요.")
    
    while True:  # 메인 루프
        # 통화 선택
        currency_name, currency_symbol, currency_code, currency_unit = None, None, None, None
        while True:
            print("\n변환할 통화를 선택하세요:")
            print("1. 달러 (USD)")
            print("2. 일본 엔화 (JPY)")
            choice = input("선택 (1 또는 2): ")
            
            if choice == '1':
                currency_name = "달러"
                currency_symbol = "$"
                currency_code = "USD"
                currency_unit = 1
                break
            elif choice == '2':
                currency_name = "엔화"
                currency_symbol = "¥"
                currency_code = "JPY"
                currency_unit = 100
                break
            else:
                print("1 또는 2를 입력해주세요.")
        
        # 환율 설정
        exchange_rate = None
        while True:
            try:
                if currency_code == "JPY":
                    if jpy_rate:
                        print(f"\n현재 실시간 환율: 100{currency_name} = {jpy_rate:,.2f}원")
                        use_current = input("실시간 환율을 사용하시겠습니까? (y/n, 뒤로가기: b): ")
                        if use_current.lower() == 'b':
                            break
                        if use_current.lower() == 'y':
                            exchange_rate = jpy_rate
                            break
                    user_input = input(f"\n100{currency_name} = ? 원 (환율 입력, 뒤로가기: b): ")
                else:
                    if usd_rate:
                        print(f"\n현재 실시간 환율: 1{currency_name} = {usd_rate:,.2f}원")
                        use_current = input("실시간 환율을 사용하시겠습니까? (y/n, 뒤로가기: b): ")
                        if use_current.lower() == 'b':
                            break
                        if use_current.lower() == 'y':
                            exchange_rate = usd_rate
                            break
                    user_input = input(f"\n1{currency_name} = ? 원 (환율 입력, 뒤로가기: b): ")
                
                if user_input.lower() == 'b':
                    break
                
                exchange_rate = float(user_input)
                
                if exchange_rate <= 0:
                    print("환율은 0보다 커야 합니다. 다시 입력해주세요.")
                    continue
                break
            except ValueError:
                print("숫자를 입력해주세요.")
        
        if exchange_rate is None:  # 뒤로가기 선택
            continue
        
        if currency_code == "JPY":
            print(f"\n설정된 환율: 100{currency_name} = {exchange_rate:,.2f}원")
        else:
            print(f"\n설정된 환율: 1{currency_name} = {exchange_rate:,.2f}원")
        print("-" * 50)
        
        # 변환 방향 선택
        direction = None
        while True:
            print("\n변환 방향을 선택하세요:")
            print(f"1. 원화 → {currency_name}")
            print(f"2. {currency_name} → 원화")
            direction_input = input("선택 (1 또는 2, 뒤로가기: b): ")
            
            if direction_input.lower() == 'b':
                break
            elif direction_input in ['1', '2']:
                direction = direction_input
                break
            else:
                print("1 또는 2를 입력해주세요.")
        
        if direction is None:  # 뒤로가기 선택
            continue
        
        print("-" * 50)
        
        # 금액 입력 및 변환
        while True:
            print("\n변환할 금액을 입력하세요 (뒤로가기: b, 종료: q)")
            
            if direction == '1':
                user_input = input("원화 금액: ")
            else:
                if currency_code == "JPY":
                    user_input = input(f"{currency_name} 금액: ")
                else:
                    user_input = input(f"{currency_name} 금액: ")
            
            if user_input.lower() == 'q':
                print("\n프로그램을 종료합니다.")
                return
            
            if user_input.lower() == 'b':
                print("\n이전 단계로 돌아갑니다.")
                break
            
            try:
                amount = float(user_input)
                
                if amount < 0:
                    print("금액은 0 이상이어야 합니다.")
                    continue
                
                # 변환 계산
                if direction == '1':  # 원화 → 외화
                    foreign_amount = amount / exchange_rate * currency_unit
                    
                    if currency_code == "JPY":
                        print(f"\n>>> {amount:,.0f}원 = {currency_symbol}{foreign_amount:,.0f}")
                    else:
                        print(f"\n>>> {amount:,.0f}원 = {currency_symbol}{foreign_amount:,.2f}")
                
                else:  # 외화 → 원화
                    krw_amount = amount * exchange_rate / currency_unit
                    
                    if currency_code == "JPY":
                        print(f"\n>>> {currency_symbol}{amount:,.0f} = {krw_amount:,.0f}원")
                    else:
                        print(f"\n>>> {currency_symbol}{amount:,.2f} = {krw_amount:,.0f}원")
                
            except ValueError:
                print("올바른 숫자를 입력해주세요.")

if __name__ == "__main__":
    main()
