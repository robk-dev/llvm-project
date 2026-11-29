#import <Foundation/Foundation.h>

@interface Counter : NSObject {
  int _count;
}
- (int)count;
@end

@implementation Counter
- (int)count {
  return _count;
}
@end

int main() {
  Counter *counter = [Counter new];
  return [counter count]; // break here
}
