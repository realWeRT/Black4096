from kivy.app import App
from kivy.uix.button import Button # кнопка
from kivy.uix.label import Label # надпись
from kivy.uix.boxlayout import BoxLayout # макет (это тоже виджет!)
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
import random
import itertools

class MyApp(App):
   def build(self):
      HaveFirst = False #значит на поле уже есть отмеченная первая
      HaveSecond = False #флга того что есть и вторая отмеченная

      GameMatrix = []#массив кнопок он же список списков

      Window.size = (512, 720)

      Score = Label(text='Очки:') 

      MainLayouts = BoxLayout(orientation='vertical')#главный слой  

      TopLayout = BoxLayout(orientation='horizontal', 
      size_hint=(1, 0.33))#для очков
      MiddleLayout = BoxLayout(orientation='horizontal')#для игры
      BottomLayout = BoxLayout(orientation='horizontal')#для фигурок

      GridGame = GridLayout(rows=8, cols=8)#это сетка для игры

      FigurePlace = GridLayout()#плейс ля фигурок

      TopLayout.add_widget(Score)#добавили очки
      MiddleLayout.add_widget(GridGame)#добавили поле для игры
      BottomLayout.add_widget(FigurePlace)#добавим плейс для фигурок      

      MainLayouts.add_widget(TopLayout)
      MainLayouts.add_widget(MiddleLayout)
      MainLayouts.add_widget(BottomLayout)

      def Deal(selfGB): #selfGB - self кнопка которая жмет
         HaveFirst = False #---флаг присутствия первого блока---
         HaveSecond = False #---флаг присутствия второго блока---
         
         flattened_list = list(itertools.chain.from_iterable(GameMatrix))

        #---узнаем. есть ли на карте кубик с уже первым отмеченным---
         for i in flattened_list:
            if i.isFirst == True:
               HaveFirst = True#---и если есть хоть 1 то сообщим это флагу
        #------------------------------------------------------------

        #---узнаем что по второму----------------
         for i in flattened_list:
            if i.isSecond == True:
               HaveSecond = True #---и если есть второй то тож сообщим об этом
        #---------------------------------------------------


         if HaveFirst == False:
            selfGB.isFirst = True
            selfGB.text = "isFirst!"
         else:
            if HaveSecond == False:            
               selfGB.isSecond = True
               selfGB.text = "isSecond!"           
  
               for i in flattened_list:
                  if i.isFirst == True:
                     go1  = i       
                  if i.isSecond == True:
                     go2  = i       
               Score.text = go1.name + " " + go2.name            
               go1.isFirst = False #снимем с них флаги что нажаты
               go2.isSecond = False
               go1.number = go1.number * 2
               go2.number = go2.number * 2
               go1.text = str(go1.number)
               go2.text = str(go2.number)    

      def GetRandomBitDigital():
         colors = {1: '#FF0000', 2: '#00FF00', 4: '#0000FF', 
         8: '#FFFF00', 16: '#FFC0CB', 
         32: '#ADD8E6', 64: '#800080', 128: '#808000', 
         256: '#00FFFF', 512: '#9ACD32', 1024: '#FFA500'}
         power = random.choice(list(colors.keys()))
         return power, colors[power]

      #создание матрицы
      for i in range(GridGame.rows):
         row = []
         for j in range(GridGame.cols): 
            number, color = GetRandomBitDigital()             
            GameBlock = Button(size_hint=(None, None), 
            size=(64, 64), background_color=color) 
            GameBlock.name = "GB" + str(i) + str(j)
            GameBlock.pos_x = i
            GameBlock.pos_y = j
            GameBlock.isFirst = False
            GameBlock.isSecond = False
            GameBlock.number = number
            GameBlock.BGcolor = color
            GameBlock.bind(on_press = Deal)
            GameBlock.text = str(number)
            GridGame.add_widget(GameBlock)                
            row.append(GameBlock)  
         GameMatrix.append(row)

      print(GameMatrix[5][4].name)      

      return MainLayouts 

app = MyApp()
MyApp().run()