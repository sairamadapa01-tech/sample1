saleamt=float(input("enter sale amount"))

if saleamt >=1000:
    disc=saleamt*15/100
    gst=saleamt*10/100
else:
    disc=saleamt*10/100
    gst=saleamt*7.5/100
payamt=saleamt+gst-disc
print= (payamt)

