import numpy as np
import scipy.io as io




import os
import os.path as osp
import cv2
from PIL import Image


def create_dir_not_exist(path):
    if not os.path.exists(path):
        #os.mkdir(path) # 只能创建一级目录
        os.makedirs(path) # 可以创建多级目录


#def read_rename_save(img_root):

def remove_repeat(data_list):
    '''
    使用内置set方法去重
    '''
    return list(set(data_list))

def gen_query(gallery_path):
    pre_id = 1
    cam_dict={}
    img_id_list=[]
    save_path = './query_3'
    create_dir_not_exist(save_path)
    img_names = os.listdir(gallery_path)
    for img_name in img_names:
        img_id = int(img_name.split('_')[0])
        #print(img_id)
        img_id_list.append(img_id)
        
        if pre_id != img_id:
            # print('write')
            if len(cam_dict)<2:
                print(pre_id,img_name)
            for k,v in cam_dict.items():
                try:
                    index = np.random.choice(range(len(v)-1),3)
                except:
                    try:
                        index = np.random.choice(range(len(v)-1),3)
                    except:
                        index = [0]
                print(index)
                index=list(set(index))
                print(index)
                #exit()
                for idx in index:
                    query_img_name = v[idx]
                    query_img_path = os.path.join(gallery_path, query_img_name)
                    # print(query_img_path)
                    query_img = cv2.imread(query_img_path)
                    cv2.imwrite(os.path.join(save_path,query_img_name),query_img)
                    #print('select image', query_img_name)
            cam_dict.clear()


            cam_name = img_name.split('_',-1)[1]
            if cam_name not in cam_dict.keys():
                cam_dict[cam_name] = [img_name]
            else:
                cam_dict[cam_name].append(img_name)
            pre_id = img_id
        else:    
            cam_name = img_name.split('_',-1)[1]
            if cam_name not in cam_dict.keys():
                cam_dict[cam_name] = [img_name]
            else:
                cam_dict[cam_name].append(img_name)
            #pre_id = img_id
    img_id_list = remove_repeat(img_id_list)
    
    print(len(img_id_list))  
    img_id_list = sorted(img_id_list) 
    print(sum(img_id_list))

gen_query('./bounding_box_test')



