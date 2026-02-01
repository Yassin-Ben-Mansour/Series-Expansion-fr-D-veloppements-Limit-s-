from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication


def ln(n):
    chs = ""
    for i in range(1, n + 1):
        chs += "(x**" + str(i) + "/" + str((-1)**(i - 1) * i) + ") + "
    return chs + "o(x**" + str(n) + ")"


def fact(n):
    if(n == 0):
        return 1
    else:
        return n * fact(n - 1)


def cos(n):
    chs = "1 + "
    e = 1
    for i in range(2, n + 1, 2):
        e *= -1
        chs += "(x**" + str(i) + "/" + str(e * fact(i)) + ") + "
    return chs + "o(x**" + str(n) + ")"


def sin(n):
    chs = ""
    e = -1
    for i in range(1, n + 1, 2):
        e *= -1
        chs += "(x**" + str(i) + "/" + str(e * fact(i)) + ") + "
    return chs + "o(x**" + str(n) + ")"


def exp(n):
    chs = "1 + "
    for i in range(1, n + 1):
        chs += "(x**" + str(i) + "/" + str(fact(i)) + ") + "
    return chs + "o(x**" + str(n) + ")"


def puiss(n, a):
    chs = "1 + "
    p = 1
    for i in range(1, n + 1):
        p *= a - i + 1
        chs += str(p / fact(i)) + "x**" + str(i) + " + "
    return chs + "o(x**" + str(n) + ")"


def frac1(n):
    chs = "1 - "
    for i in range(1, n + 1):
        if(i % 2 != 0):
            chs += "x**" + str(i) + " + "
        else:
            chs += "x**" + str(i) + " - "
    return chs[:-2] + "+ o(x**" + str(n) + ")"


def frac2(n):
    chs = "1 + "
    for i in range(1, n + 1):
        chs += "x**" + str(i) + " + "
    return chs + "o(x**" + str(n) + ")"


def play():
    n = windows.ln.text()
    a = windows.la.text()
    if(not(n.isdecimal() and float.is_integer(float(n)) and (a.isdecimal() or (a == "" and windows.bpuiss.isChecked() == False) or (a[0]=="-" and a[1:].isdecimal())))):
        msg="Veiller donner des valeurs valides"
    else:
        n=int(n)
        if(a!=""):
            a=int(a)
        if(windows.bln.isChecked()):
            msg = ln(n)
        elif(windows.bexp.isChecked()):
            msg = exp(n)
        elif(windows.bcos.isChecked()):
            msg = cos(n)
        elif(windows.bsin.isChecked()):
            msg = sin(n)
        elif(windows.bfract1.isChecked() or (windows.bpuiss.isChecked() and a == -1)):
             msg = frac1(n)
        elif(windows.bfract2.isChecked()):
            msg = frac2(n)
        elif(windows.bpuiss.isChecked()):
            msg = puiss(n,a)
        else:
            msg = "Veuillez selectionner une fonction!"
            
    windows.res.setText(msg)


app=QApplication([])
windows=loadUi("interface.ui")
windows.show()
windows.b1.clicked.connect(play)
app.exec_()

