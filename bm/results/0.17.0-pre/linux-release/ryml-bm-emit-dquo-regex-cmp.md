## emit benchmark: dquo-regex

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dquo-regex-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dquo-regex-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dquo-regex

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dquo-regex-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dquo-regex-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dquo-regex: MB/s](./ryml-bm-emit-dquo-regex-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dquo-regex-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dquo-regex: CPU time](./ryml-bm-emit-dquo-regex-cmp-cpu_time_ms.png)](./ryml-bm-emit-dquo-regex-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: dquo-regex                                  |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  517.80 |  50.21x | 4920.95% |          0.54 |       0.02x |     -98.01% |
| ryml.tree         |  509.04 |  49.36x | 4836.02% |          0.55 |       0.02x |     -97.97% |
| fyaml_str_reserve |   39.65 |   3.84x |  284.50% |          7.11 |       0.26x |     -73.99% |
| fyaml_str         |   39.62 |   3.84x |  284.16% |          7.12 |       0.26x |     -73.97% |
| fyaml_ostream     |   38.43 |   3.73x |  272.67% |          7.33 |       0.27x |     -73.17% |
| yamlcpp_          |   10.31 |   1.00x |    0.00% |         27.33 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

