#include <iostream>
using namespace std;
void linear(int a[], int k, int n){
int i;
 for(i=0;i<=n;i++){
  if(k==a[i]){
   cout<<"This Student Attended the Training Program.\n";
   return;
   }  
 }
 cout<<"This Student Did Not Attend the Training Program.\n";
}
void binary(int a[], int k, int n){
 int high=n-1, low=0, mid;
 
 while (low<=high){
 mid=(low+high)/2;
  if(a[mid]==k){
   cout<<"This Student Attended the Training Program.\n";
   return;
  }
  else if(k<a[mid]){
  high=mid-1;    
  }
  else{
  low=mid+1;
  }
 }
 cout<<"This Student Did Not Attend Training Program.\n";
}
 
int main(){
int ch, n, k, a[50], i;
 do{
  cout<<"1. Linear Search\n";
  cout<<"2. Binary Search\n";
  cout<<"3. Exit\n";
  cout<<"Enter Your Choice: ";
  cin>>ch;
  switch(ch){
   case 1:
	cout<<"Enter Number of Students who attended the training: ";
	cin>>n;
	cout<<"Enter Roll numbers of all Students who attended:\n";
	for(i=0;i<n;i++){
 	cin>>a[i];
 	}
 	cout<<"Enter Roll no. which you want to Search: ";
 	cin>>k;
 	linear(a,k,n);
	break;
   case 2:
	cout<<"Enter Number of Students who attended the training: ";
	cin>>n;
	cout<<"Enter Roll numbers of all Students who attended in a Sorted Manner:\n";
	for(i=0;i<n;i++){
 	cin>>a[i];
 	}
 	cout<<"Enter Roll no. which you want to Search: ";
 	cin>>k;
 	binary(a,k,n);
	break;
   case 3:
	cout<<"Thanks for using our Program.\n";
	break;
 	}
   }
  while(ch!=3);
  return 0;
 }

