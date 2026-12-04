// Count k-step extensions of an incoming east edge. Enforce self avoidance
// throughout the block, including the vertex immediately before the block.
#include <cstdio>
#include <cstdlib>
const int W=51,C=25;
bool used[W][W];
long long hist[23][W][W][4];
const int dx[]={1,0,-1,0},dy[]={0,1,0,-1};
int K;
void visit(int n,int x,int y,int dir){
    ++hist[n][x][y][dir];
    if(n==K)return;
    for(int d=0;d<4;++d){
        int u=x+dx[d],v=y+dy[d];
        if(used[u][v])continue;
        used[u][v]=true;
        visit(n+1,u,v,d);
        used[u][v]=false;
    }
}
int main(int argc,char**argv){
    K=argc>1?atoi(argv[1]):15;
    if(K<1 || K>22)return 2;
    used[C-1][C]=used[C][C]=true;
    visit(0,C,C,0);
    for(int n=0;n<=K;++n)for(int x=0;x<W;++x)for(int y=0;y<W;++y)
        for(int d=0;d<4;++d)if(hist[n][x][y][d])
            printf("%d %d %d %d %lld\n",n,x-C,y-C,d,hist[n][x][y][d]);
}
