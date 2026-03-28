#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"
#include <chrono>
#include <memory>
#include <string>

using namespace std::chrono_literals;

class MinimalCppPublisher : public rclcpp::Node
{
public:
    MinimalCppPublisher() : Node("minimal_cpp_publisher"), count_(0)
    {
        // Fixed: Use publisher_ to match the private variable name
        publisher_ = this->create_publisher<std_msgs::msg::String>("/cpp_example_topic", 10);
        
        timer_ = this->create_wall_timer(
            500ms, std::bind(&MinimalCppPublisher::timerCallback, this));
            
        RCLCPP_INFO(this->get_logger(), "Publishing at 2Hz");
    }

private:
    void timerCallback() {
        auto message = std_msgs::msg::String();
        message.data = "Hello World! " + std::to_string(count_++);
        publisher_->publish(message);
    }

    size_t count_;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char* argv[]) {
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<MinimalCppPublisher>());
    rclcpp::shutdown();
    return 0;
}