def double(arr):
    resultado=[]
    for num in arr:
        resultado.append(num *2)
    return resultado

def maximum(arr):
    if not arr: 
        return None
    
    mayor=arr[0]
    for num in arr:
        if num>mayor:
            mayor=num
    return mayor

def average(arr):
    if not arr:
        return 0

    suma=sum(arr)
    cantidad=len(arr)
    return suma/cantidad

def main():
    lista1 = [1, 2, 3, 4, 5]
    lista2 = [10, 50, 20, 5]
    lista3 = [-5, -10, 0, 10]
    print(f"--- Prueba con lista: {lista1} ---")
    print(f"Doble: {double(lista1)}")
    print(f"Maximo: {maximum(lista1)}")
    print(f"Promedio: {average(lista1)}")
    print()

    print(f"--- Prueba con lista: {lista2} ---")
    print(f"Doble: {double(lista2)}")
    print(f"Maximo: {maximum(lista2)}")
    print(f"Promedio: {average(lista2)}")
    print()

    print(f"--- Prueba con lista: {lista3} ---")
    print(f"Doble: {double(lista3)}")
    print(f"Maximo: {maximum(lista3)}")
    print(f"Promedio: {average(lista3)}")

if __name__ == "__main__":
    main()