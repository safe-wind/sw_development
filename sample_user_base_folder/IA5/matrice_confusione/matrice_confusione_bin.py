import numpy as np

def confusion(y_real:list, y_pred:list):

    if len(y_real) != len(y_pred):
        
        return('errore, le liste devono avere la stessa lunghezza')

    #creo il confusion matrix
    confusion_matrix = np.zeros([2,2])

    for x in range(len(y_real)):
        if y_real[x]==0 and y_pred[x]==0:
            confusion_matrix[0][0]+=1
        elif y_real[x]==0 and y_pred[x]==1:
            confusion_matrix[0][1]+=1
        elif y_real[x]==1 and y_pred[x]==0:
            confusion_matrix[1][0]+=1
        else:
            confusion_matrix[1][1]+=1
    return print(confusion_matrix) 

#CON NUMERI DI CLASSI VAriabili

def confusion_var(y_real:list, y_pred:list):

# Confusion Matrix
    set_1 = set(y_real)
    len_matrix = len(set_1)

    confusion_matrix = np.zeros([len_matrix,len_matrix])
# print(confusion_matrix)
# print(confusion_matrix[0][0])

# input:  2 liste 



    for i in range((len_matrix)): # ciclo su tutti gli indici del campione 
        real = y_real[i] # etichetta real del i-esimo campione
        predittivo = y_pred[i] # etichetta predetta per lo stesso campione 
        confusion_matrix[predittivo][real] += 1 # aggiorno la confusion matrix, aggiungendo 1 alla cella corrispondente alla coppia (predittivo, real)

    return print(confusion_matrix) 

if __name__ == "__main__":

    confusion_var(y_real = [1, 0, 1, 1,2],y_pred = [1, 0, 0, 1])