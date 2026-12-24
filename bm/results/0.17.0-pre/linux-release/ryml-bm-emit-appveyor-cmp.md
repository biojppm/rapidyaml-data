## emit benchmark: appveyor

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-appveyor-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-appveyor-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: appveyor

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-appveyor-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-appveyor-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-appveyor: MB/s](./ryml-bm-emit-appveyor-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-appveyor-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-appveyor: CPU time](./ryml-bm-emit-appveyor-cmp-cpu_time_ms.png)](./ryml-bm-emit-appveyor-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                   emit benchmark: appveyor                                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  941.18 |  81.67x | 8066.84% |          0.00 |       0.01x |     -98.78% |
| ryml.tree         | 1045.64 |  90.73x | 8973.29% |          0.00 |       0.01x |     -98.90% |
| fyaml_str_reserve |   80.01 |   6.94x |  594.28% |          0.03 |       0.14x |     -85.60% |
| fyaml_str         |   80.05 |   6.95x |  594.59% |          0.03 |       0.14x |     -85.60% |
| fyaml_ostream     |   74.08 |   6.43x |  542.77% |          0.03 |       0.16x |     -84.44% |
| yamlcpp_          |   11.52 |   1.00x |    0.00% |          0.18 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

