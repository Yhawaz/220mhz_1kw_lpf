#uhhhh pt2


#wheelers
# L(uh)=D^2*N^2/(18*D)+40*l



#this is inches stupid yabi
# l=(D^2*N^2-L*18*D)/(40L)

#18->457.2
#40->1016
#lets say all D are the same 

#so drill is 6mm 15awg is 1.63


#uh to nh is 1e-6 to 1e-9
#i think?????
induct_vals=[49.39e-3,60.56e-3,59.24e-3,26.24e-3]
D_1=7.63 #6mm *1.63
D_2=6.63 #5mm *1.63
N_1=4
N_2=3

#i wanan find L 
def wheelers(L,D,N):
    return (D**2*N**2-L*457.2*D)/(1016*L)
print(wheelers(induct_vals[0],D_1,N_1))
print(wheelers(induct_vals[1],D_1,N_1))
print(wheelers(induct_vals[2],D_1,N_1))
print(wheelers(induct_vals[3],D_2,N_2))
