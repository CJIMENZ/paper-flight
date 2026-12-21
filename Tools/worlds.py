random.seed(614)
rand=random.uniform
pick=random.choice
dark='141D34'
gold='FFAC43_3'
ice='44ECFD_3'
red='F62B50_4'
def orb(x,y,z,w,d,h,color,**kw):return shape(x,y,z,w,d,h,color,'Sphere',**kw)
def rod(x,y,z,w,h,color,**kw):return shape(x,y,z,w,w,h,color,'Cylinder',**kw)
def cone(x,y,z,w,h,color):return shape(x,y,z,w,w,h,color,'Cone')
def beam(x,y,z,w,d,h,color,tilt):
    return shape(x,y,z,w,d,h,color,rot=(0,tilt,0))
for world in range(6):
    offset=world*400
    sky=['19104A_1','F9C996_1','EA793B_1','74CEDC_1','263765_1','065980_1'][world]
    road=['1B2342','977566','CB8A48','83A647','A9D8F1','193450'][world]
    sun=[ice,'FFF7BE_3','FFE56B_3','FFFFDF_3','9CCBFF_2','68DDFA_2'][world]
    shape(24,-92,16,400,2,170,sky,shadow=False)
    orb(42,-76,11,15,1,15,sun,shadow=False)
    shape(24,0,-.22,150,80,.42,road)
    for i in range(75):
        x=rand(-40,92)
        y=rand(-64,-34)
        h=rand(6,30)
        if world in [0,1,5]:
            shape(x,y,h/2,rand(3,8),4,h,['41346B','A36F63','905535','315251','39477C','134970'][world])
        else:
            cone(x,y,0,rand(10,35),h*1.75,['463767','926460','BB653E','4F9377','425381','10506B'][world])
    if world==0:
        for i in range(26):
            x=i*3.7-22
            y=rand(-24,-10)
            h=rand(5,23)
            shape(x,y,h/2,3.4,4,h,pick([dark,'292350','303673']))
            shape(x-1.45,y+2.03,h/2,.09,.1,h,pick([ice,red,'BB65FF_4']))
            for j in range(12):
                shape(x,y+2.03,rand(.5,h),rand(.6,2.6),.06,.07,pick([ice,gold,'C550FF_2']))
        for i in range(-5,19):
            x=i*3.5
            shape(x,0,.003,3.45,4,.012,'2F3350')
            for sign in (-1,1):
                shape(x,sign*1.8,.02,3.36,.04,.02,ice if sign<0 else red)
                shape(x,sign*2.25,.25,.14,.15,.54,dark)
            if i%3==0:
                shape(x,-3,2,.15,.15,4,dark)
                shape(x,-2.6,4,.22,1.3,.11,ice)
                shape(x,-3,3,.95,.15,1.4,'B12567')
                for k in range(3):beam(x,-2.9,2.65+.32*k,.6,.05,.09,'FFDBDB_3',20)
    if world==1:
        wood='47262A'
        for i in range(-5,17):
            x=i*4.1
            y=rand(-11,-6)
            h=rand(3.7,6)
            shape(x,y,h/2,4,3,h,pick(['FFD499','E09B69','F3C886']))
            for sign in (-1,1):
                beam(x+sign*1.1,y,h+.84,3.1,3.9,.24,'91373A',-sign*42)
                shape(x+sign*1.88,y+1.52,h/2,.2,.18,h,wood)
                beam(x+sign*.9,y+1.56,h-.85,2.5,.18,.13,wood,sign*42)
                shape(x+sign*.77,y+1.62,1.6,.8,.1,1.1,gold)
            shape(x,y+1.6,h-1.85,4,.2,.16,wood)
            shape(x,y+1.6,h,4,.2,.19,wood)
            shape(x+1.5,y,h+1,.47,.6,2.6,'613D39')
            if i%2:
                for k in range(8):
                    shape(x-1.5+k*.42,y+2.36,2.41,.42,1.9,.12,'BB3037' if k%2 else 'FFE7C0',rot=(20,0,0))
                shape(x,y+3,.48,3,.8,.96,wood)
                for k in range(10):orb(x+rand(-1.4,1.4),y+3,1.05,.22,.22,.22,pick(['D43517','FAA134']))
        for x in range(-18,80,10):
            rod(x,-25,6,5,12,'916B62')
            cone(x,-25,15,6,7,'354462')
            rod(x,-25,19,.09,3,wood)
            shape(x+.8,-25,20,1.6,.1,.84,'C92D37')
        for i in range(170):
            shape(rand(-8,56),rand(-2.5,2.5),-.017,rand(.22,.6),.27,.045,pick(['AC8970','846451','C39875']))
    if world==2:
        for i in range(70):
            x=rand(-15,68)
            y=rand(-21,-5)
            size=rand(.6,3)
            shape(x,y,size*.3,size*1.7,size,size,pick(['62342F','A54226','924C31','624844','E8974A']),rot=(rand(-40,40),rand(-39,39),rand(-90,90)))
        for i in range(-3,11):
            x=i*6.2
            y=rand(-5.3,-3.4)
            rust=pick(['742924','BF532B','695142'])
            beam(x,y,.48,4,1.65,.81,rust,7)
            beam(x-.1,y,1.1,2.5,1.47,.68,'413839',7)
            beam(x-.1,y,1.46,2.55,1.52,.11,rust,7)
            for sign in (-1,1):
                rod(x+sign*1.22,y+.84,.37+.16*sign,.85,.3,'27222C',rot=(90,0,0))
                rod(x+sign*1.22,y+1,.37+.16*sign,.46,.04,rust,rot=(90,0,0))
            orb(x+1,y+1,-.35,5,2,1.3,'D79051')
            shape(x-1,-9,3,.18,.18,7,'342935',rot=(0,13,0))
            shape(x-1.65,-9,5.6,2.1,.16,.16,'342935')
        for i in range(85):
            shape(rand(-8,56),rand(-2,2),.02,rand(.06,.32),.12,.13,'9C5834',rot=(14,14,rand(-90,90)))
    if world==3:
        for i in range(37):
            x=rand(-18,74)
            y=rand(-24,-4)
            h=rand(3.7,9)
            rod(x,y,h*.38,.55,h*.8,'573429')
            for k in range(5):
                orb(x+rand(-1.9,1.9),y+rand(-1,1),h+rand(-1.3,1),4,3.6,3.5,pick(['407F33','82BC39','246446','76AB28']))
            for k in range(6):
                orb(x+rand(-2,2),y+1.5,h-1.33+rand(-.7,.7),.35,.35,.4,'FF6224_1')
        for x in (4,23,39,58):
            orb(x,-20,3,10,6,16,'385857')
            for k in range(8):
                rod(x+k*.38,-16,5,.49,rand(9,11),pick(['77E3F8_1','C4F9EC_1']))
        for i in range(150):
            x=rand(-10,61)
            y=pick([-1,1])*rand(1.18,3)
            orb(x,y,0,1.1,.9,rand(.4,1.1),pick(['5F9D30','96C438','277D44']))
            orb(x,y,.46,.18,.2,.22,pick(['FFC01E_1','F44060_1','FFFBDC_1']))
    if world==4:
        for i in range(60):
            x=rand(-28,74)
            y=rand(-26,-6)
            h=rand(2,12)
            for j in range(3):
                cone(x,y,h*(.34+.23*j),h*(.6-.13*j),h*.64,'244060')
                cone(x,y,h*(.42+.23*j),h*(.5-.13*j),h*.55,'C8E7FF')
        for i in range(6):
            x=i*12-8
            shape(x,-5,1,4,3,2,'384862')
            for j in range(3):
                shape(x-1+j,-3.47,1,.71,.08,.78,gold)
            for sign in (-1,1):beam(x+sign*1.1,-5,2.7,2.9,4,.22,'E5F6FF',-sign*33)
        for i in range(85):
            x=rand(-12,67)
            orb(x,rand(-3,-1.7),0,rand(.8,3),1.8,rand(.25,1.2),'D9F4FF')
            orb(x,rand(-6,1),rand(.4,5),.044,.044,.044,'FAFFFF_2')
        for i in range(80):
            x=i*1.5-36
            shape(x,-31,11+3*sin(x*.17),1.6,.4,2+1.5*cos(x*.4),'39BCB7_1',rot=(0,17,0),shadow=False)
    if world==5:
        for i in range(-10,26):
            x=i*2.9
            y=rand(-27,-11)
            h=rand(2,14)
            rod(x,y,h/2,2.4,h,'10506B')
            orb(x,y,h,2.54,2.54,2.5,'24B4C9')
            rod(x,y,h-.1,2.61,.12,ice)
        for i in range(-4,16):
            x=i*4.4
            shape(x,0,.003,4.3,4,.01,'264967')
            for sign in [-1,1]:
                shape(x,1.76*sign,.02,4.2,.1,.05,ice)
                shape(x,2*sign,.34,.13,.14,.68,dark)
            for k in range(9):
                a=k*pi/8
                shape(x,-3.3*cos(a),3.3*sin(a),.18,.19,1.42,'173753',rot=(math.degrees(a),0,0))
        for i in range(65):
            x=rand(-10,61)
            y=rand(-10,-4)
            z=rand(.55,6)
            size=rand(.28,1.18)
            color=pick(['F7984A','41BCC9','4E8DB7','E7D768'])
            orb(x,y,z,size,.21*size,.4*size,color)
            shape(x+.5*size,y,z,.26*size,.06,.26*size,color,rot=(0,45,0))
        for i in range(90):
            x=rand(-10,60)
            y=rand(-7,-3)
            orb(x,y,0,.53,.6,rand(.5,2.8),pick(['F05660','A64083','228197']))
    print('WR world complete',world)

