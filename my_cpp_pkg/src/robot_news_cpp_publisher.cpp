#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/msg/string.hpp"

using namespace std::chrono_literals ;

class RobotNews: public rclcpp::Node
{
   
    public:
        RobotNews(): Node("robot_news_publisher")  , robot_name_("7ntera")
        {
            publisher_ = this->create_publisher<example_interfaces::msg::String>("robot_news"  , 10 );

             RCLCPP_INFO(this->get_logger() , "Robot News Cpp Node Started .....");
            timer_ = this -> create_wall_timer( 1s,
                                               std::bind(&RobotNews::robot_news_publisher , this));
        }

    private:
        void robot_news_publisher(){
                robot_name_ = "hamada" ;
                auto msg = example_interfaces::msg::String();
                msg.data = std::string("Hello from ") + robot_name_ + std::string(" robot");
                publisher_->publish(msg);
            }

        rclcpp::TimerBase::SharedPtr timer_ ;
        rclcpp::Publisher<example_interfaces::msg::String>::SharedPtr publisher_ ;
        std::string robot_name_ ; 
};  

int main(int argc , char **argv){
        rclcpp::init(argc ,argv);
        auto node = std::make_shared<RobotNews>();
        rclcpp::spin(node);
        rclcpp::shutdown();
    return 0;
}
