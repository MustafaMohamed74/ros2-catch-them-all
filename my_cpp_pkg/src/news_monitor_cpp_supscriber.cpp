#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/msg/string.hpp"

using namespace std::placeholders ;

class NewsMonitorNode: public rclcpp::Node
{
   
        
    public:
        NewsMonitorNode(): Node("news_monitor_cpp") 
        {
            subscriber_ = this->create_subscription<example_interfaces::msg::String>("robot_news" , 10 , 
                std::bind(&NewsMonitorNode::News_monitor_callback , this  ,_1));

            RCLCPP_INFO(this->get_logger() , "Robot News Monitor CPP Node Started ........");
           
        }

    private:
        void News_monitor_callback(const example_interfaces::msg::String::SharedPtr recived_msg){

            RCLCPP_INFO(this->get_logger() , "Recived : %s" , recived_msg->data.c_str());
            }
        rclcpp::TimerBase::SharedPtr timer_ ;
        rclcpp::Subscription<example_interfaces::msg::String>::SharedPtr subscriber_ ;
        
     
};  

int main(int argc , char **argv){
        rclcpp::init(argc ,argv);
        auto node = std::make_shared<NewsMonitorNode>();
        rclcpp::spin(node);
        rclcpp::shutdown();
    return 0;
}
