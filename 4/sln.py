def chunkcheck(chunks):
    result = False
    for k in range(0,len(chunks[0])):
        
        slicey = [ch[k] if len(ch) > k else None for ch in chunks]
        slicey = [None if item == "?" else item for item in slicey]
        slicey = [ugh for ugh in slicey if ugh is not None]
        #print("do any of these overlap?",slicey)
        if len(set(slicey)) <2: #if everything is the same
            #print("no overlap")
            result = True
        else:
            #print("yes overlap")
            return False

    return result

def check(barcode):
    colors = "roygbv"
    # if it's only '?'
    if not any(item in barcode for item in colors):
        return 1
    
    # try chunk sizes
    for i in range(1,len(barcode)):
        chunks = [barcode[j:j+i] for j in range(0,len(barcode),i)]
        #print("chunk size: ",i)
        #print("chunks:",chunks)
        # iterate through char of chunk, and if it lines up we're good
        if chunkcheck(chunks):
            #print("result:", len(chunks[0]))
            #print("\n")
            return len(chunks[0])
            
    return len(barcode)

def partone(barcodes):
    total = 0
    for barcode in barcodes:
        total += check(barcode) 
    return total

def parttwo(barcodes):
    long_barcode = "".join(barcodes)
    return check(long_barcode)

with open("input.txt","r") as file1:
    barcodes = [line.strip() for line in file1.readlines()]

print(partone(barcodes))
print(parttwo(barcodes))