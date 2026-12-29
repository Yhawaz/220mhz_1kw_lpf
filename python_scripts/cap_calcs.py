import math
#im bored on winterbreak lets write these from scratch #yay

#equations liek
#C=K*E_0*A/D
#(C*D)/(k*e_0)

#assuming rt durroid 6035htc so
dk=3.6
d=1.524e-3 #mm mili is 10^-3 right?
e_0=8.854e-12
#all in metric im not doing imperal lolz
def find_cap_size(cap):
    #this returns in m
    return (cap*d)/(dk*e_0)

##all cur caps
caps=[10.5e-12,23.7e-12,24.22e-12,19.75e-12]

def find_sizes():
    for i in range(len(caps)):
        cap_area_mm=find_cap_size(caps[i])*1e6 #turns m^2 into mm^2
        cap_area_cm=find_cap_size(caps[i])*1e4 #turns m^2 into mm^2
        #print("cap",i+1,"val in mm^2",cap_area_mm)
        print("cap",i+1,"val in cm^2",cap_area_cm)

#esr time!
loss_factor=.0013 #@10ghz but whatever dude
#equation here is like tan(loss_factor)/(2pi*f*C)

f=225e6#(225 mhz)
def find_esrs():
    for i in range(len(caps)):
        cap_esr=math.tan(loss_factor)/(2*math.pi*f*caps[i])
        print("cap",i+1,"esr",cap_esr)

#find_sizes() 
find_esrs()
