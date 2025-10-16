import matplotlib.pyplot as plt
class point :
    def __init__(self , x , y):
        self.x = x
        self.y = y

    def __str__(self):
        return(f' ({self.x} , {self.y}) ')

# =======================================================================
    
    def line_equation(self , other):
        m = (other.y - self.y) / ( other.x - self.x)  # حساب الميل
        c = self.y - m * self.x  # حساب المقطع
        return m , c
    
# ========================================================================

    def draw_line(self , other):
        m , c = self.line_equation(other)
        x_points = [ self.x , other.x]
        y_points = [ self.y , other.y]

        plt.scatter( x_points , y_points , color = 'red' , label = 'Points')

        plt.plot(x_points, y_points, color='blue', label=f'y = {m}x + {c}')

        plt.title(" draw line between two pointss ")

        plt.xlabel ('X')
        plt.ylabel ('Y')

        plt.legend()
        plt.grid(True)
        plt.show()

        return m , c
    
    # ===============================================================================

p1 = point(1 , 2)
p2 = point(5 , 6)

m,c = p1.line_equation(p2)

print(f'Eqiuation between {p1} , {p2} -->  y = {m}x + {c}')

p1.draw_line(p2)