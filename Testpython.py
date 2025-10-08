import numpy as np
# Ma trận số lượng bán ra (Q)
Q = np.array([[120, 150, 200, 180], [100, 130, 220, 210], [140, 160, 180, 200]])
# Vector giá bán P 
P = np.array([15, 20, 10, 12])
# Vector chi phí nhập C
C = np.array([12, 15, 7, 9])
print(Q.shape)
print(P.shape)
print(C.shape)
# Doanh thu từng chi nhánh
D = Q.dot(P)
print("Doanh thu:", D)
# Chi nhánh doanh thu cao nhất  
E = np.argmax(D)+1
print("Doanh thu cao nhất:", E)
# Chi phí từng chi nhánh
F = Q.dot(C)
print("Chi phí:", F)
# Lợi nhuận từng chi nhánh
L = D - F
print("Lợi nhuận:", L)
# Chi nhánh lời nhiều nhất
A = np.argmax(L)+1
print("Chi nhánh:", A)
# Tổng số lượng bán ra theo mặt hàng
total_qty = Q.sum(axis=0)
# Doanh thu theo mặt hàng
D_items = total_qty * P

print("Tổng số lượng bán ra theo mặt hàng:", total_qty)
print("Doanh thu theo mặt hàng:", D_items)
print("Mặt hàng doanh thu cao nhất:", np.argmax(D_items))
