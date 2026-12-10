# find most common (last 3 at the bottom)
cat input.txt | sort | uniq -c | sort -r | tail -n 3 | awk '{print $2}' | paste -sd "*" - | bc

# find least common (last 3 at the bottom)
cat input.txt | sort | uniq -c | sort

multiply the values