/******* With OOP ********/
#include "rclcpp/rclcpp.hpp"

class MyNode: public rclcpp::Node
{
   
        
    public:
        MyNode(): Node("first_cpp_node") 
        {
            RCLCPP_INFO(this->get_logger() , "Hello from first cpp node");
            timer_ = this -> create_wall_timer(std::chrono::seconds(1) ,
                                               std::bind(&MyNode::timer_callback , this));
        }

    private:
        void timer_callback(){
            RCLCPP_INFO(this->get_logger() , "Hello : %d", counter_);
            counter_ += 1 ;
            }
        rclcpp::TimerBase::SharedPtr timer_ ;
        int counter_ = 0 ;
};  

int main(int argc , char **argv){
        rclcpp::init(argc ,argv);
        auto node = std::make_shared<MyNode>();
        rclcpp::spin(node);
        rclcpp::shutdown();
    return 0;
}



/******* Without OOP ********/


// #include "rclcpp/rclcpp.hpp"
// int main(int argc , char **argv){
//     rclcpp::init(argc ,argv);

//     auto node = std::make_shared<rclcpp::Node>("first_cpp_node");
//     RCLCPP_INFO(node->get_logger() , "Hello from first cpp node");
//     rclcpp::spin(node);
//     rclcpp::shutdown();

//     return 0 ;
// }