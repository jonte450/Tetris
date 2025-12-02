import blocks
import random
import pygame

class TetrisBlock:
    
    def __init__(self,width):
        self.blockSize = 25;
        self.xBlockPos = width//2-(2*self.blockSize);
        self.yBlockPos = 0;
        self.color = self.createColor();
        self.blockpos = random.choice(blocks.shapes);
        self.block = self.blockpos[0];
        self.rotateIndex = 0;
        
    def BlockLocked(self, matrix,height,width):
        for rowI, row in enumerate(self.block):
            for colI, check in enumerate(row):
                if check == 1:
                    X = self.xBlockPos + (self.blockSize*colI);
                    Y = self.yBlockPos + (self.blockSize*rowI);
                    saveX = X // self.blockSize;
                    saveY = Y // self.blockSize;
                    if 0 <=saveX < width and 0<= saveY < height:
                        matrix[saveY][saveX] = self.color;
    
    def rotate(self):
        self.rotateIndex = (self.rotateIndex+1)% len(self.blockpos);
        self.block = self.blockpos[self.rotateIndex];
   
    def createColor(self):
        red = random.randint(0,255);
        blue = random.randint(0,255);
        green = random.randint(0,255);
        randomColor = (red,blue,green);
        return randomColor;
        
    def draw(self,screen):
        blockSize = 25;
        for rowIndex,row in enumerate(self.block):
            for colIndex, check in enumerate(row):
                if check == 1:
                    drawX = self.xBlockPos+(self.blockSize*colIndex);
                    drawY = self.yBlockPos+(self.blockSize*rowIndex);
                    drawShape = (drawX,drawY,blockSize,blockSize);
                    pygame.draw.rect(screen,self.color,drawShape);
                    pygame.draw.rect(screen,(25,25,25),drawShape,1); 
     