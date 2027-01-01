import math
#im bored on winterbreak lets write these from scratch #yay

#equations liek
#C=K*E_0*A/D
#(C*D)/(k*e_0)

#assuming rt durroid 6035htc so
e_0=8.854e-12
#all in metric im not doing imperal lolz

#i should generalize these cause i think rt drroid 6035htc is out of stock :sob
def find_cap_size(cap,dk,d):
    #this returns in m
    return (cap*d)/(dk*e_0)

##all cur caps
caps=[10.5e-12,23.7e-12,24.22e-12,19.75e-12]

def find_sizes(dk,d):
    for i in range(len(caps)):
        cap_area_mm=find_cap_size(caps[i],dk,d)*1e6 #turns m^2 into mm^2
        cap_area_cm=find_cap_size(caps[i],dk,d)*1e4 #turns m^2 into cm^2
        #print("cap",i+1,"val in mm^2",cap_area_mm)
        print("cap",i+1,"val in cm^2",cap_area_cm)

#esr time!

#equation here is like tan(loss_factor)/(2pi*f*C)

f=225e6#(225 mhz)
def find_esrs(loss_factor):
    for i in range(len(caps)):
        cap_esr=math.tan(loss_factor)/(2*math.pi*f*caps[i])
        print("cap",i+1,"esr",cap_esr)

#rt durroid 6035htc
#dk=3.6
#d=1.524e-3 #mm mili is 10^-3 right?
#loss_factor=.0013

#rt duroid 6002
dk=2.94
d=.762e-3 #mm mili is 10^-3 right?
loss_factor=.0013

#rt duroid 6101
#dk=10.2
#d=.762e-3 #mm mili is 10^-3 right?
#loss_factor=.0025

find_sizes(dk,d) 
find_esrs(loss_factor)

