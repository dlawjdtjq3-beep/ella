// 전역 변수
let selectedCurrency = null;
let selectedRate = null;
let selectedDirection = null;
let realtimeRates = { usd: 0, jpy: 0, cny: 0 };

// 초기화
document.addEventListener('DOMContentLoaded', function() {
    loadRealtimeRates();
});

// 실시간 환율 가져오기
async function loadRealtimeRates() {
    try {
        const response = await fetch('/api/rates');
        const data = await response.json();
        
        if (data.success) {
            realtimeRates = { usd: data.usd, jpy: data.jpy, cny: data.cny };
            document.getElementById('usd-rate').textContent = data.usd.toLocaleString();
            document.getElementById('jpy-rate').textContent = data.jpy.toLocaleString();
            document.getElementById('cny-rate').textContent = data.cny.toLocaleString();
        } else {
            document.getElementById('usd-rate').textContent = '불러오기 실패';
            document.getElementById('jpy-rate').textContent = '불러오기 실패';
            document.getElementById('cny-rate').textContent = '불러오기 실패';
        }
    } catch (error) {
        console.error('환율 정보를 불러오는데 실패했습니다:', error);
    }
}

// 단계 이동
function goToStep(step) {
    document.querySelectorAll('.step').forEach(el => el.classList.remove('active'));
    document.getElementById(`step${step}`).classList.add('active');
}

// 통화 선택
function selectCurrency(currency) {
    selectedCurrency = currency;
    
    let currencyName, currencyUnit, currencyCode;
    if (currency === 'usd') {
        currencyName = '달러';
        currencyUnit = '1';
        currencyCode = 'USD';
    } else if (currency === 'jpy') {
        currencyName = '엔화';
        currencyUnit = '100';
        currencyCode = 'JPY';
    } else {
        currencyName = '위안';
        currencyUnit = '1';
        currencyCode = 'CNY';
    }
    
    document.getElementById('rate-title').textContent = `${currencyName} 환율 설정`;
    document.getElementById('rate-label').textContent = `${currencyUnit} ${currencyCode} = `;
    document.getElementById('custom-rate').value = '';
    
    // 외화 이름 업데이트
    document.getElementById('foreign-name-1').textContent = currencyName;
    document.getElementById('foreign-name-2').textContent = currencyName;
    
    goToStep(2);
}

// 실시간 환율 사용
function useRealtimeRate() {
    let rate;
    if (selectedCurrency === 'usd') {
        rate = realtimeRates.usd;
    } else if (selectedCurrency === 'jpy') {
        rate = realtimeRates.jpy;
    } else {
        rate = realtimeRates.cny;
    }
    
    if (rate > 0) {
        document.getElementById('custom-rate').value = rate.toLocaleString();
    } else {
        alert('실시간 환율 정보를 불러올 수 없습니다. 수동으로 입력해주세요.');
    }
}

// 환율 설정 입력 필드에도 컴마 추가
function formatRateInput(event) {
    const input = event.target;
    const cursorPosition = input.selectionStart;
    const oldValue = input.value;
    const oldLength = oldValue.length;
    
    // 포맷팅
    const formatted = formatNumberWithComma(oldValue);
    input.value = formatted;
    
    // 커서 위치 조정
    const newLength = formatted.length;
    const diff = newLength - oldLength;
    input.setSelectionRange(cursorPosition + diff, cursorPosition + diff);
}

// 환율 확인
function confirmRate() {
    const rateValue = document.getElementById('custom-rate').value;
    const rate = removeComma(rateValue);
    
    if (!rate || rate <= 0) {
        alert('올바른 환율을 입력해주세요.');
        return;
    }
    
    selectedRate = rate;
    
    let currencyName, currencyUnit, currencyCode;
    if (selectedCurrency === 'usd') {
        currencyName = '달러';
        currencyUnit = '1';
        currencyCode = 'USD';
    } else if (selectedCurrency === 'jpy') {
        currencyName = '엔화';
        currencyUnit = '100';
        currencyCode = 'JPY';
    } else {
        currencyName = '위안';
        currencyUnit = '1';
        currencyCode = 'CNY';
    }
    
    document.getElementById('selected-rate-display').textContent = 
        `설정된 환율: ${currencyUnit} ${currencyCode} = ${selectedRate.toLocaleString()}원`;
    
    goToStep(3);
}

// 변환 방향 선택
function selectDirection(direction) {
    selectedDirection = direction;
    
    let currencyName, currencyUnit, currencyCode;
    if (selectedCurrency === 'usd') {
        currencyName = '달러';
        currencyUnit = '1';
        currencyCode = 'USD';
    } else if (selectedCurrency === 'jpy') {
        currencyName = '엔화';
        currencyUnit = '100';
        currencyCode = 'JPY';
    } else {
        currencyName = '위안';
        currencyUnit = '1';
        currencyCode = 'CNY';
    }
    
    document.getElementById('final-rate-display').textContent = 
        `환율: ${currencyUnit} ${currencyCode} = ${selectedRate.toLocaleString()}원`;
    
    if (direction === 'krw_to_foreign') {
        document.getElementById('direction-display').textContent = `원화 → ${currencyName}`;
        document.getElementById('input-label').textContent = '원화 금액';
        document.getElementById('input-currency').textContent = 'KRW';
        document.getElementById('result-currency').textContent = currencyCode;
    } else {
        document.getElementById('direction-display').textContent = `${currencyName} → 원화`;
        document.getElementById('input-label').textContent = `${currencyName} 금액`;
        document.getElementById('input-currency').textContent = currencyCode;
        document.getElementById('result-currency').textContent = 'KRW';
    }
    
    document.getElementById('amount-input').value = '';
    document.getElementById('result-amount').textContent = '0';
    
    goToStep(4);
}

// 숫자에 컴마 추가
function formatNumberWithComma(value) {
    // 숫자만 추출
    const number = value.replace(/[^\d]/g, '');
    if (!number) return '';
    
    // 컴마 추가
    return parseInt(number).toLocaleString();
}

// 컴마 제거하고 숫자만 반환
function removeComma(value) {
    return parseFloat(value.replace(/,/g, '')) || 0;
}

// 금액 입력 필드에 컴마 자동 추가
function formatAmountInput(event) {
    const input = event.target;
    const cursorPosition = input.selectionStart;
    const oldValue = input.value;
    const oldLength = oldValue.length;
    
    // 포맷팅
    const formatted = formatNumberWithComma(oldValue);
    input.value = formatted;
    
    // 커서 위치 조정
    const newLength = formatted.length;
    const diff = newLength - oldLength;
    input.setSelectionRange(cursorPosition + diff, cursorPosition + diff);
    
    // 변환 실행
    convertAmount();
}

// 금액 변환
async function convertAmount() {
    const inputValue = document.getElementById('amount-input').value;
    const amount = removeComma(inputValue);
    
    if (!amount || amount < 0) {
        document.getElementById('result-amount').textContent = '0';
        return;
    }
    
    try {
        const response = await fetch(
            `/api/convert?currency=${selectedCurrency}&direction=${selectedDirection}&amount=${amount}&rate=${selectedRate}`
        );
        const data = await response.json();
        
        document.getElementById('result-amount').textContent = data.result.toLocaleString();
    } catch (error) {
        console.error('변환 실패:', error);
    }
}

// 처음으로 돌아가기
function resetAll() {
    selectedCurrency = null;
    selectedRate = null;
    selectedDirection = null;
    
    document.getElementById('custom-rate').value = '';
    document.getElementById('amount-input').value = '';
    document.getElementById('result-amount').textContent = '0';
    
    goToStep(1);
}
