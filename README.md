# cicd2-lab7-rabbitmq

# CI/CD 2 — Lab 7: RabbitMQ

## Lab Overview

In this lab, I used RabbitMQ with FastAPI and a Python worker to send and process orders asynchronously. I also tested message acknowledgements, prefetch settings and competing consumers.

## Lab Questions

**1. What is the difference between a producer, a queue and a consumer?**

The producer sends messages to RabbitMQ. The queue holds messages until they are delivered, and the consumer receives and processes them.

**2. When the worker was stopped, why did the Ready count increase?**

The Ready count increased because orders were being published, but there was no worker available to receive them.

**3. What changed in RabbitMQ Management while the worker was processing a message?**

The Consumers count showed 1 and the Unacknowledged count increased while the worker processed an order. After the worker acknowledged the message, the Unacknowledged count decreased.

**4. What does HTTP 202 Accepted tell the client, and what does it not guarantee?**

HTTP 202 means the order has been accepted for later processing. It does not guarantee that the worker has successfully completed the order.

**5. Why is await useful when a FastAPI endpoint communicates with RabbitMQ?**

`await` allows the function to pause while waiting for RabbitMQ without blocking the event loop, so other requests can be handled.

**6. What changed when you set prefetch_count=2? Did the worker process two orders at the same time?**

RabbitMQ could deliver up to two unacknowledged messages to the worker. However, the worker still processed one order at a time because of the sequential message-processing loop.

**7. With two consumers using prefetch_count=1, what did the Consumers and Unacknowledged counts show?**

The Consumers count increased to 2. The Unacknowledged count could reach 2 because each worker could receive one unacknowledged message. The workers processed alternating orders during my test.

**8. What happened when one worker stopped before acknowledging an order? Why can the same message be delivered twice?**

When I stopped Worker A before it acknowledged its order, RabbitMQ redelivered the unfinished message to Worker B. This happens because RabbitMQ has not received confirmation that the message was processed successfully.

**9. In your own words, what does an event loop do while an async function is awaiting a network operation?**

The event loop allows other tasks to run while an asynchronous function waits for a network response. When the response becomes available, the paused function can continue.

## Conclusion

I successfully created a FastAPI producer and RabbitMQ consumer, processed orders, tested different prefetch settings, demonstrated competing consumers and added a delivery method to the order messages.


---

# CI/CD 2 — Lab 8: RabbitMQ Fanout and Topic Routing

## Lab Overview

In this lab, I used RabbitMQ fanout and topic exchanges to send events to different queues. I tested independent subscribers, routing patterns and an audit queue.

## Lab 8 Questions

**1. What is the difference between two consumers sharing one queue and two subscriber queues bound to a fanout exchange?**

When two consumers share one queue, they compete for messages, so each message goes to one consumer. With a fanout exchange, each bound queue receives its own copy of the message.

**2. When Analytics was stopped, what happened to its Ready count and to Notification processing?**

The Analytics Ready count increased because its listener was stopped. Notification continued processing messages normally. When Analytics restarted, it processed its waiting message.

**3. What is the difference between `order.*` and `order.#`? Give an example that matches one but not the other.**

`order.*` matches exactly one word after `order`, while `order.#` matches zero or more words. For example, `order.created.online` matches `order.#` but not `order.*`.

**4. Why did the `event_listener.py` program work for different queues without new Python code?**

The program uses `sys.argv[1]` to read the queue name from the terminal command. This lets the same listener connect to different queues without changing the Python code.

**5. What is a poison message, and why does dead lettering require a configured route?**

A poison message is a message that repeatedly fails during processing, such as invalid JSON. Dead lettering requires a configured dead-letter exchange and destination queue so rejected messages can be routed somewhere for inspection.

## Lab 8 Conclusion

I successfully created fanout and topic exchanges, tested routing patterns and demonstrated how separate queues receive independent copies of events. I also created an audit subscriber that receives both order and payment events.

## Screenshots

### Fanout Queues

![RabbitMQ Fanout Queues](screenshots/lab8-fanout.png)

### Topic Bindings

The topic bindings were verified using the RabbitMQ
Management API because the exchange details page
was not opening correctly.

![RabbitMQ Topic Bindings](screenshots/lab8-topic-bindings.png)