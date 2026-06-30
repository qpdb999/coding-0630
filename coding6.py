#삽입 정렬(Insertion Sort)

data = [5, 2, 4, 6, 1, 3]

def insertion_sort(arr):
    #두번째 원소부터 시작
    for i in range(1, len(arr)):
        key = arr[i]
        j= i-1

        while j >=0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -=1
        arr[j+1] = key      #알맞은 위치에 key 삽입
        return arr
print(insertion_sort(data))

#최선의 경우 (Best Case) [1, 2, 3, 4, 5] 비교만 수행 O(n)
#이동할 데이터가 없음
#최악의 경우 (Worst Case) [5, 4, 3, 2, 1] O(n^2)
#새 원소를 넣을때 마다 팜의 모든 원소르르 이동해야함
#시간복잡도
#O(n^2)
#p134~157p

#p 158~163
#선택 정렬 (Selection Sort)
#선택 정렬은 가장 작은 값을 찾아 맨 앞자리와 교환하는 방식

data = [5, 2, 4, 1, 3]

def selection_sort(arr):
    n = len(arr)
    for i in range(n-1):# 정렬할 위치를 하나씩 선택
        min_idx = i #최소값 위치 저장

        for j in range(i+1,n): #나머지 구간에서 최소값 찾기
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i],arr[min_idx] = arr[min_idx], arr[i]
        #최소값과 현재 위치 교환
    return arr

data = [5, 2, 4, 1, 3]
print(selection_sort(data))
#삽입정렬 : 새 책을 올바른 위치에 꽃는다
#선택정렬 : 남은 책들 중 가장 작은
#번호 책을 찾아 맨 앞으로 가져온다
