## emit benchmark: trusty

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-trusty-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-trusty-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: trusty

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-trusty-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-trusty-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-trusty: MB/s](./ryml-bm-emit-trusty-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-trusty-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-trusty: CPU time](./ryml-bm-emit-trusty-cmp-cpu_time_ms.png)](./ryml-bm-emit-trusty-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                    emit benchmark: trusty                                    |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  717.70 |  53.73x | 5273.32% |          0.08 |       0.02x |     -98.14% |
| ryml.tree         |  828.37 |  62.02x | 6101.82% |          0.07 |       0.02x |     -98.39% |
| fyaml_str_reserve |   58.78 |   4.40x |  340.07% |          1.01 |       0.23x |     -77.28% |
| fyaml_str         |   59.36 |   4.44x |  344.41% |          1.00 |       0.23x |     -77.50% |
| fyaml_ostream     |   51.34 |   3.84x |  284.38% |          1.16 |       0.26x |     -73.98% |
| yamlcpp_          |   13.36 |   1.00x |    0.00% |          4.45 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

