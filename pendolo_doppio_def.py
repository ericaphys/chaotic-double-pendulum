import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def forza(y):
    m1=1
    m2=1
    l1=1
    l2=1
    g=9.81
    f=np.zeros(4,dtype=np.float64)
    f[0]=y[2]
    f[1]=y[3]
    f[2]=-(1/((m1+m2*(1-np.cos(y[0]-y[1])**2))*l1))*(m2*l2*np.sin(y[0]-y[1])*(y[3]**2)+g*(m1+m2)*np.sin(y[0])-np.cos(y[0]-y[1])*(-m2*l1*np.sin(y[0]-y[1])*(y[2]**2)+m2*g*np.sin(y[1])))
    f[3]=(-1/((m2-(m2**2)/(m1+m2)*np.cos(y[0]-y[1])**2)*l2))*(-(m2/(m2+m1))*np.cos(y[0]-y[1])*(m2*l2*np.sin(y[0]-y[1])*y[3]**2+g*(m1+m2)*np.sin(y[0]))-m2*l1*np.sin(y[0]-y[1])*(y[2]**2)+m2*g*np.sin(y[1]))
    return f


def runge_kutta(y):
    dt=0.001
    Y1=y
    Y2=Y1+forza(Y1)*dt/2
    Y3=Y1+forza(Y2)*dt/2
    Y4=Y1+forza(Y3)*dt
    y1=y+(forza(Y1)+2.0*forza(Y2)+2.0*forza(Y3)+forza(Y4))*dt/6.0
    return y1


def animazione(dt,t,coord,coord2, trail_length=500):
    #questa funzione crea un'animazione della traiettoria del pendolo doppio
    #coord è un array di numpy (4,N) con N numero di passi contente le 4 coordinate
    #cartesiane ad ogni passo temporale (x1,y1,x2,y2), l'orgine degli assi conincide 
    #con il punto fisso del pendolo
    #dt è il time step in secondi
    #t è un array di numpy (N) contentente il numero di passi, usato solo per ricavare N
    #trail_length, parametro opzionale, dice quanti passi tenere per graficare anche la traiettoria
    fig, ax = plt.subplots()
    #inizializzazione primo pendolo
    l1x=np.zeros((2),dtype=np.float64)#coordinate x della stanga        67yyyyyyyyyyyyyyyyyyyyyhuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu
    l1y=np.zeros((2),dtype=np.float64)#coordinate y della stanga
    history2x = np.zeros(( trail_length))
    history2y = np.zeros(( trail_length))
    history3x = np.zeros(( trail_length))
    history3y = np.zeros(( trail_length))
    
    l1x[0]=0
    l1y[0]=0
    l1x[1]=coord[0,0]
    l1y[1]=coord[1,0]
    line1 = ax.plot(l1x,l1y)[0]
    l2x=np.zeros((2),dtype=np.float64)
    l2y=np.zeros((2),dtype=np.float64)
    l2x[0]=coord[0,0]
    l2y[0]=coord[1,0]
    l2x[1]=coord[2,0]
    l2y[1]=coord[3,0]
    line2 = ax.plot(l2x,l2y)[0]



    #inizializzazione stanghette secondo pendolo
    l3x=np.zeros((2), dtype=np.float64)
    l3y=np.zeros((2), dtype=np.float64)
    l4x=np.zeros((2), dtype=np.float64)
    l4y=np.zeros((2), dtype=np.float64)

    l3x[0]=0
    l3y[0]=0
    l3x[1]=coord2[0,0]
    l3y[1]=coord2[1,0]

    l4x[0]=coord2[0,0]
    l4y[0]=coord2[1,0]
    l4x[1]=coord2[2,0]
    l4y[1]=coord2[3,0]

    line3= ax.plot(l3x,l3y)[0]
    line4= ax.plot(l4x, l4y)[0]
    history4x = np.zeros(( trail_length))
    history4y = np.zeros(( trail_length))
    history5x = np.zeros(( trail_length))
    history5y = np.zeros(( trail_length))




    # Traiettorie
    trail2 = ax.plot(history2x, history2y, 'b-', alpha=0.5)[0]
    trail3 = ax.plot(history3x, history3y, 'g-', alpha=0.5)[0]
    trail4 = ax.plot(history4x, history4y, 'c-', alpha=0.5)[0]
    trail5 = ax.plot(history5x, history5y, 'm-', alpha=0.5)[0]

    
    # Dischi
    disc1, = ax.plot([], [], 'ro', markersize=10)  # Disco rosso per il primo punto
    disc2, = ax.plot([], [], 'bo', markersize=10)  # Disco blu per il secondo punto
    disc3, = ax.plot([], [], 'go', markersize=10)  # Disco verde per il terzo punto
    disc4, = ax.plot([], [], 'co', markersize=10)  # Disco ciano per il quarto punto
    disc5, = ax.plot([], [], 'mo', markersize=10)  # Disco magenta per il quinto punto

    

    ax.set(xlim=[-4, 4], ylim=[-4, 4], xlabel='X [m]', ylabel='Y [m]')
    ax.legend()


    def update(frame):
        l1x[0]=0
        l1y[0]=0
        l1x[1]=coord[0,frame]
        l1y[1]=coord[1,frame]
        l2x[0]=coord[0,frame]
        l2y[0]=coord[1,frame]
        l2x[1]=coord[2,frame]
        l2y[1]=coord[3,frame]
        line1.set_xdata(l1x)
        line1.set_ydata(l1y)
        line2.set_xdata(l2x)
        line2.set_ydata(l2y)

        l3x[0]=0
        l3y[0]=0
        l3x[1]=coord2[0,frame]
        l3y[1]=coord2[1,frame]
        l4x[0]=coord2[0,frame]
        l4y[0]=coord2[1,frame]
        l4x[1]=coord2[2,frame]
        l4y[1]=coord2[3,frame]
        line3.set_xdata(l3x)
        line3.set_ydata(l3y)
        line4.set_xdata(l4x)
        line4.set_ydata(l4y)
         # Aggiorna i dischi
        disc1.set_data([0], [0])  # Origine (0,0)
        disc2.set_data([coord[0,frame]], [coord[1,frame]])  # Secondo punto
        disc3.set_data([coord[2,frame]], [coord[3,frame]])  # Terzo punto
        
        disc4.set_data([coord2[0,frame]], [coord2[1,frame]])  # Secondo punto
        disc5.set_data([coord2[2,frame]], [coord2[3,frame]])  # Terzo punto
        

        # Aggiorna le traiettorie
        history2x = np.zeros(( trail_length))
        history2y = np.zeros(( trail_length))
        history3x = np.zeros(( trail_length))
        history3y = np.zeros(( trail_length))

        history4x = np.zeros(( trail_length))
        history4y = np.zeros(( trail_length))
        history5x = np.zeros(( trail_length))
        history5y = np.zeros(( trail_length))

        frame_in=max(frame-trail_length,0)
        for ifr in range(frame-frame_in):
            history2x[ifr]=coord[0,ifr+frame_in]
            history2y[ifr]=coord[1,ifr+frame_in]
            history3x[ifr]=coord[2,ifr+frame_in]
            history3y[ifr]=coord[3,ifr+frame_in]

            history4x[ifr]=coord2[0,ifr+frame_in]
            history4y[ifr]=coord2[1,ifr+frame_in]
            history5x[ifr]=coord2[2,ifr+frame_in]
            history5y[ifr]=coord2[3,ifr+frame_in]
        
        
        trail2.set_data(history2x, history2y)
        trail3.set_data(history3x, history3y)
        trail4.set_data(history4x, history4y)
        trail5.set_data(history5x, history5y)

        #fig.canvas.draw_idle()
        #history3 = np.roll(history3, -1, axis=1)
        #history3[:, -1] = [coord[2,frame], coord[3,frame]]
        #trail3.set_data(history3[0, :], history3[1, :])
        
        return line1, line2,line3, line4, disc1, disc2, disc3, disc4, disc5, trail2, trail3, trail4, trail5


    ani = animation.FuncAnimation(fig=fig, func=update, frames=len(t), interval=int(dt*1000),blit=True)
    plt.show(block=True)


def energia(y):
    m1=1
    m2=1
    l1=1
    l2=1
    g=9.81
    U=-(m1+m2)*g*l1*np.cos(y[0])-m2*g*l2*np.cos(y[1])
    K=0.5*m1*(l1**2)*(y[2]**2)+0.5*m2*((l1**2)*(y[2]**2)+(l2**2)*(y[3]**2))+m2*l1*l2*np.cos(y[0]-y[1])*y[2]*y[3]
    return U+K

def main():
    l1=1
    l2=1
    dt=0.001
    N=10000
    theta1p=0
    theta2p=0
    theta1=5*np.pi/180#179*np.pi/180
    theta2=np.sqrt(2)*theta1#179*np.pi/180

    theta12=178*np.pi/180
    theta22=178*np.pi/180
    theta12p=0
    theta22p=0

    y=np.zeros(4, dtype=np.float64)
    y[0]=theta1
    y[1]=theta2
    y[2]=theta1p
    y[3]=theta2p

    y2=np.zeros(4, dtype=np.float64)
    y2[0]=theta12
    y2[1]=theta22
    y2[2]=theta12p
    y2[3]=theta22p


    coord=np.zeros((4,N),dtype=np.float64)
    coord2=np.zeros((4,N), dtype=np.float64)
    t1=np.zeros(N, dtype=np.float64)
    t2=np.zeros(N, dtype=np.float64)
    en_mecc=np.zeros(N, dtype=np.float64)
    en_mecc2=np.zeros(N, dtype=np.float64)
    t=np.linspace(0,N,N)

    for i in range(N):
        coord[0,i]=l1*np.sin(y[0]) #posizione x1
        coord[1,i]=-l1*np.cos(y[0])#posizione y1
        coord[2,i]=l1*np.sin(y[0])+l2*np.sin(y[1])#posizione x2
        coord[3,i]=-l1*np.cos(y[0])-l2*np.cos(y[1])#posizione y2
       
        coord2[0,i]=l1*np.sin(y2[0]) #posizione x1
        coord2[1,i]=-l1*np.cos(y2[0])#posizione y1
        coord2[2,i]=l1*np.sin(y2[0])+l2*np.sin(y2[1])#posizione x2
        coord2[3,i]=-l1*np.cos(y2[0])-l2*np.cos(y2[1])#posizione y2
        en_mecc[i]=energia(y)
        en_mecc2[i]=energia(y2)
        
        t1[i]=y[0]
        t2[i]=y[1]
        
        y=runge_kutta(y)
        y2=runge_kutta(y2)
        #print(en_mecc[i])
        
    print(en_mecc)
    
    fig, ax = plt.subplots(2)#definiamo un grafico

    plt.rcParams.update({'font.size': 12})#cambiamo il font
    ax[0].set_ylim(25,35)
    
    ax[0].plot(t, en_mecc,  ls='-', label="energia pendolo 1")#grafico
    ax[0].plot(t, en_mecc2, ls='-', label="energia pendolo 2")
    
    ax[1].plot(t, t1, ls='-', label="theta1")
    ax[1].plot(t, t2, ls='-', label="theta2")
    #plt.plot(1, 100)
    plt.show(block=True)
    animazione(dt,t,coord, coord2,trail_length=500)


if __name__=="__main__":
    main()
