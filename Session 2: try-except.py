try:
    buy = int(input('قیمت خرید:'))
    
    try:
        sell = int(input('قیمت فروش:'))
        
        amount = float(input('مقدار را وارد کنید:'))
        
        if buy <= 0 or sell <= 0:
            raise ValueError('خطای مقدار خرید یا فروش')

        elif amount <= 0:
            raise ValueError('خطای مقدار')
        
        else:
            if (sell-buy)*amount > 0:
                print('سود')
            elif (sell-buy)*amount < 0:
                print('ضرر کردی')
            else:
                print('بدون سودوضرر')
                
    except ValueError as e:
        print(e)
    
except ValueError :
    print('حرف نزن')

except Exception as b:
    print('خطای غیرمنتظره',b)
    
finally:
    print('پایان')


