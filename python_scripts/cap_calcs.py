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

#spits out in mm^2(mm^2 so the scaling by the 10e3 gets squared)
##all cur caps
caps=[10.5e-12,23.7e-12,24.22e-12,19.75e-12]
for i in range(len(caps)):
    cap_area_mm=find_cap_size(caps[i])*1e6 #turns m^2 into mm^2
    cap_area_cm=find_cap_size(caps[i])*1e4 #turns m^2 into mm^2
    cap_val=1+i
    #print("cap",cap_val,"val in mm^2",cap_area_mm)
    print("cap",cap_val,"val in cm^2",cap_area_cm)

#esr time!

    



    
