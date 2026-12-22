class StockSpanner {
    Stack<int[]> prices; 

    public StockSpanner() {
        this.prices = new Stack<>();
    }
    
    public int next(int price) {
        if (this.prices.isEmpty()){
            this.prices.push(new int[]{price , 1});
            return 1;
        }

        int count = 1;

        while( !this.prices.isEmpty() && this.prices.peek()[0] <= price){
            count += this.prices.peek()[1];
            this.prices.pop();
        }

        this.prices.push(new int[]{price , count});

        return count;
    }
}

/**
 * Your StockSpanner object will be instantiated and called as such:
 * StockSpanner obj = new StockSpanner();
 * int param_1 = obj.next(price);
 */